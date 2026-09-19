from __future__ import annotations

import json
from html import escape
from typing import Any


def render_dashboard_html(reports_data: dict[str, Any]) -> str:
    payload = json.dumps(reports_data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AgentAudit-LookSec Dashboard</title>
<style>
:root{{--bg:#f5f7f8;--surface:#fff;--line:#d9e0e6;--text:#1d252d;--muted:#607080;--accent:#0f6b74;--dark:#202a33;--critical:#8f1f2c;--high:#c43825;--medium:#a86700;--low:#3f7d4a;--info:#4d6378;--radius:8px;--shadow:0 12px 28px rgba(29,37,45,.08)}}
[data-theme="dark"]{{--bg:#151b22;--surface:#1e2731;--line:#2d3845;--text:#d2dbe3;--muted:#7a8e9e;--shadow:0 12px 28px rgba(0,0,0,.3)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--text);font:14px/1.55 "Segoe UI","Microsoft YaHei",Arial,sans-serif;transition:background .3s,color .3s}}
header{{background:var(--dark);color:#fff;padding:18px 28px;border-bottom:4px solid var(--accent);display:flex;justify-content:space-between;align-items:center}}
header h1{{font-size:22px;letter-spacing:0}}
.header-right{{display:flex;gap:12px;align-items:center}}
.theme-toggle{{background:var(--accent);color:#fff;border:none;border-radius:6px;padding:6px 14px;cursor:pointer;font:inherit;font-size:12px;font-weight:700}}
.theme-toggle:hover{{opacity:.85}}
main{{max-width:1480px;margin:0 auto;padding:20px 24px 40px}}
.tabs{{display:flex;gap:0;border-bottom:2px solid var(--line);margin-bottom:20px}}
.tab{{padding:10px 22px;border:none;background:none;color:var(--muted);font:inherit;font-size:14px;font-weight:600;cursor:pointer;border-bottom:2px solid transparent;margin-bottom:-2px;transition:color .2s,border-color .2s}}
.tab:hover{{color:var(--text)}}
.tab.active{{color:var(--accent);border-bottom-color:var(--accent)}}
.panel{{display:none}}
.panel.active{{display:block}}
.metrics{{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin-bottom:20px}}
.metric{{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:14px 16px;box-shadow:var(--shadow);transition:background .3s}}
.metric span{{display:block;color:var(--muted);font-size:11px;text-transform:uppercase;letter-spacing:.5px}}
.metric strong{{display:block;font-size:26px;line-height:1.2}}
.card{{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);overflow:hidden;transition:background .3s}}
.card-header{{padding:14px 16px;border-bottom:1px solid var(--line);background:rgba(0,0,0,.02);display:flex;justify-content:space-between;align-items:center}}
[data-theme="dark"] .card-header{{background:rgba(255,255,255,.03)}}
.card-header h2{{font-size:15px}}
.card-body{{padding:0}}
.badge{{display:inline-flex;align-items:center;min-height:22px;border-radius:6px;padding:2px 8px;color:#fff;font-size:11px;font-weight:700}}
.sev-Critical{{background:var(--critical)}}.sev-High{{background:var(--high)}}.sev-Medium{{background:var(--medium)}}.sev-Low{{background:var(--low)}}.sev-Info{{background:var(--info)}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th,td{{padding:9px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}}
th{{color:var(--muted);background:rgba(0,0,0,.02);font-weight:600;position:sticky;top:0}}
[data-theme="dark"] th{{background:rgba(255,255,255,.03)}}
tr:hover{{background:rgba(15,107,116,.04)}}
a{{color:var(--accent);font-weight:600;text-decoration:none}}
a:hover{{text-decoration:underline}}
.toolbar{{display:grid;grid-template-columns:1fr 170px 190px;gap:10px;margin:16px 0}}
input,select{{width:100%;height:38px;border:1px solid var(--line);border-radius:6px;background:var(--surface);color:var(--text);padding:0 11px;font:inherit;transition:background .3s,color .3s}}
.layout{{display:grid;grid-template-columns:minmax(320px,.9fr) minmax(460px,1.5fr);gap:16px;align-items:start}}
.finding-list{{max-height:720px;overflow:auto}}
.finding-row{{display:block;width:100%;border:0;border-bottom:1px solid var(--line);background:var(--surface);color:var(--text);padding:13px 16px;text-align:left;cursor:pointer;transition:background .15s}}
.finding-row:hover,.finding-row.active{{background:rgba(15,107,116,.06)}}
.finding-title{{display:block;font-weight:700;margin-bottom:6px}}
.meta{{display:flex;gap:6px;flex-wrap:wrap;color:var(--muted);font-size:12px}}
.detail{{padding:18px}}
.detail h2{{margin-bottom:12px;font-size:20px}}
.grid2{{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}}
.field{{border:1px solid var(--line);border-radius:6px;padding:10px;background:rgba(0,0,0,.01);transition:background .3s}}
[data-theme="dark"] .field{{background:rgba(255,255,255,.02)}}
.field span{{display:block;color:var(--muted);font-size:11px;margin-bottom:3px}}
.section{{margin-top:16px}}
.section h3{{margin:0 0 8px;font-size:14px}}
pre{{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;background:#18212a;color:#f2f6f8;border-radius:6px;padding:12px;font-size:13px}}
ul{{margin:6px 0 0;padding-left:18px}}
.empty{{padding:20px;color:var(--muted);text-align:center}}
.tool-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;padding:16px}}
.tool-card{{border:1px solid var(--line);border-radius:6px;padding:10px 14px;display:flex;justify-content:space-between;align-items:center}}
.tool-card .name{{font-weight:600;font-size:13px}}
.tool-card .status{{font-size:11px;font-weight:700;padding:2px 8px;border-radius:4px}}
.tool-card .status.ok{{background:var(--low);color:#fff}}
.tool-card .status.missing{{background:var(--medium);color:#fff}}
.count{{color:var(--muted);font-size:12px}}
@media(max-width:980px){{.metrics{{grid-template-columns:repeat(2,1fr)}}.toolbar,.layout,.grid2{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<header>
<h1>AgentAudit-LookSec</h1>
<div class="header-right">
<span style="font-size:12px;color:#7a8e9e">Security Audit Dashboard</span>
<button class="theme-toggle" onclick="toggleTheme()">Dark Mode</button>
</div>
</header>
<main>
<div class="tabs">
<button class="tab active" data-tab="dashboard">Dashboard</button>
<button class="tab" data-tab="audits">Audit History</button>
<button class="tab" data-tab="report">Report Viewer</button>
<button class="tab" data-tab="tools">Tool Status</button>
</div>

<div class="panel active" id="panel-dashboard">
<section class="metrics" id="dash-metrics"></section>
<div class="card" style="margin-top:16px">
<div class="card-header"><h2>Severity Distribution</h2></div>
<div class="card-body"><table id="sev-table"><thead><tr><th>Severity</th><th>Count</th><th>Bar</th></tr></thead><tbody></tbody></table></div>
</div>
</div>

<div class="panel" id="panel-audits">
<div class="card">
<div class="card-header"><h2>Past Audits</h2><span class="count" id="audit-count"></span></div>
<div class="card-body"><table id="audit-table"><thead><tr><th>ID</th><th>Target</th><th>Mode</th><th>Date</th><th>Findings</th><th>C</th><th>H</th><th>M</th><th>L</th><th>Report</th></tr></thead><tbody></tbody></table></div>
</div>
</div>

<div class="panel" id="panel-report">
<div class="toolbar">
<input id="search" type="search" placeholder="Search title, file, category, decision">
<select id="severity"><option value="">All Severities</option></select>
<select id="decision"><option value="">All Decisions</option></select>
</div>
<section class="layout">
<div class="card">
<div class="card-header"><h2>Findings</h2><span class="count" id="finding-count"></span></div>
<div class="finding-list" id="finding-list"></div>
</div>
<div class="card">
<div class="card-header"><h2>Evidence & Validation</h2><span class="count" id="selected-id"></span></div>
<div class="detail" id="detail"></div>
</div>
</section>
</div>

<div class="panel" id="panel-tools">
<div class="card">
<div class="card-header"><h2>Scanner & Tool Availability</h2></div>
<div class="card-body"><div class="tool-grid" id="tool-grid"></div></div>
</div>
<div class="card" style="margin-top:16px">
<div class="card-header"><h2>LLM Profiles</h2></div>
<div class="card-body"><table id="llm-table"><thead><tr><th>Role</th><th>Profile</th><th>Model</th><th>API Key</th><th>Ready</th></tr></thead><tbody></tbody></table></div>
</div>
</div>
</main>

<script id="dashboard-data" type="application/json">{payload}</script>
<script>
const data=JSON.parse(document.getElementById('dashboard-data').textContent);
const audits=data.audits||[];
const report=data.current_report||null;
const tools=data.tool_status||null;
const sevOrder=['Critical','High','Medium','Low','Info'];
const sevColors={{Critical:'#8f1f2c',High:'#c43825',Medium:'#a86700',Low:'#3f7d4a',Info:'#4d6378'}};

const esc=v=>String(v??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const items=vs=>Array.isArray(vs)&&vs.length?`<ul>${{vs.map(v=>`<li>${{esc(v)}}</li>`).join('')}}</ul>`:'<p style="color:var(--muted)">No data</p>';

function toggleTheme(){{const t=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',t);document.querySelector('.theme-toggle').textContent=t==='dark'?'Light Mode':'Dark Mode'}}

document.querySelectorAll('.tab').forEach(btn=>btn.addEventListener('click',()=>{{document.querySelectorAll('.tab').forEach(b=>b.classList.remove('active'));document.querySelectorAll('.panel').forEach(p=>p.classList.remove('active'));btn.classList.add('active');document.getElementById('panel-'+btn.dataset.tab).classList.add('active')}}));

function renderDashboardMetrics(){{
  let totalFindings=0,sevCounts={{Critical:0,High:0,Medium:0,Low:0,Info:0}},totalConfirmed=0,totalNeedVerify=0;
  audits.forEach(a=>{{totalFindings+=a.findings_count||0;sevCounts.Critical+=a.critical||0;sevCounts.High+=a.high||0;sevCounts.Medium+=a.medium||0;sevCounts.Low+=a.low||0;sevCounts.Info+=a.info||0;totalConfirmed+=a.confirmed||0;totalNeedVerify+=a.needs_verification||0}});
  const vals=[['Audits',audits.length],['Findings',totalFindings],['Critical',sevCounts.Critical],['High',sevCounts.High],['Confirmed',totalConfirmed],['Needs Verify',totalNeedVerify]];
  document.getElementById('dash-metrics').innerHTML=vals.map(([l,v])=>`<div class="metric"><span>${{esc(l)}}</span><strong>${{v}}</strong></div>`).join('');
  const maxSev=Math.max(...Object.values(sevCounts),1);
  document.querySelector('#sev-table tbody').innerHTML=sevOrder.map(s=>`<tr><td><span class="badge sev-${{s}}">${{s}}</span></td><td>${{sevCounts[s]}}</td><td style="width:50%"><div style="height:16px;border-radius:4px;width:${{(sevCounts[s]/maxSev*100).toFixed(1)}}%;background:${{sevColors[s]}};min-width:4px"></div></td></tr>`).join('');
}}

function renderAuditTable(){{
  document.getElementById('audit-count').textContent=audits.length+' audits';
  document.querySelector('#audit-table tbody').innerHTML=audits.map(a=>`<tr><td><code>${{esc(a.id)}}</code></td><td>${{esc(a.target)}}</td><td>${{esc(a.mode)}}</td><td>${{esc((a.created_at||'').slice(0,19))}}</td><td>${{a.findings_count||0}}</td><td>${{a.critical||0}}</td><td>${{a.high||0}}</td><td>${{a.medium||0}}</td><td>${{a.low||0}}</td><td>${{a.reports?.html?`<a href="${{esc(a.reports.html)}}">Open</a>`:'-'}}</td></tr>`).join('');
}}

function renderToolStatus(){{
  if(!tools)return;
  const tl=tools.tools||{{}};
  document.getElementById('tool-grid').innerHTML=Object.entries(tl).map(([n,v])=>`<div class="tool-card"><span class="name">${{esc(n)}}</span><span class="status ${{v.available?'ok':'missing'}}">${{v.available?'Available':'Missing'}}</span></div>`).join('');
  const lr=tools.llm_roles||{{}};
  document.querySelector('#llm-table tbody').innerHTML=Object.entries(lr).map(([r,v])=>`<tr><td>${{esc(r)}}</td><td>${{esc(v.profile)}}</td><td>${{esc(v.model||'-')}}</td><td>${{v.api_key}}</td><td>${{v.ready?'Yes':'No'}}</td></tr>`).join('');
}}

const findings=report?.findings||[];
const reviews=new Map((report?.reviews||[]).map(i=>[i.finding_id,i]));
const validations=new Map((report?.validations||[]).map(i=>[i.finding_id,i]));
const graphs=new Map((report?.evidence_graphs||[]).map(i=>[i.finding_id,i]));
let selectedId=findings[0]?.finding_id||null;

function populateFilters(){{
  const sevs=[...new Set(findings.map(f=>f.severity).filter(Boolean))].sort((a,b)=>sevOrder.indexOf(a)-sevOrder.indexOf(b));
  const decs=[...new Set([...graphs.values()].map(g=>g.decision).filter(Boolean))].sort();
  document.getElementById('severity').innerHTML+=sevs.map(s=>`<option value="${{esc(s)}}">${{esc(s)}}</option>`).join('');
  document.getElementById('decision').innerHTML+=decs.map(d=>`<option value="${{esc(d)}}">${{esc(d)}}</option>`).join('');
}}

function visibleFindings(){{
  const q=document.getElementById('search').value.trim().toLowerCase();
  const sev=document.getElementById('severity').value;
  const dec=document.getElementById('decision').value;
  return findings.filter(f=>{{const g=graphs.get(f.finding_id);const h=[f.title,f.category,f.file_path,g?.decision].join(' ').toLowerCase();return(!q||h.includes(q))&&(!sev||f.severity===sev)&&(!dec||g?.decision===dec)}});
}}

function renderList(){{
  const vis=visibleFindings();
  if(!vis.some(f=>f.finding_id===selectedId))selectedId=vis[0]?.finding_id||null;
  document.getElementById('finding-count').textContent=vis.length+' / '+findings.length;
  document.getElementById('finding-list').innerHTML=vis.length?vis.map(f=>{{const g=graphs.get(f.finding_id);return`<button class="finding-row ${{f.finding_id===selectedId?'active':''}}" data-id="${{esc(f.finding_id)}}"><span class="finding-title">${{esc(f.title)}}</span><span class="meta"><span class="badge sev-${{esc(f.severity)}}">${{esc(f.severity)}}</span><span>${{esc(f.category)}}</span><span>${{esc(f.file_path)}}:${{f.line}}</span><span>${{esc(g?.decision||'N/A')}}</span></span></button>`}}).join(''):'<p class="empty">No findings match filters.</p>';
  document.querySelectorAll('.finding-row').forEach(r=>r.addEventListener('click',()=>{{selectedId=r.dataset.id;renderList();renderDetail()}}));
  renderDetail();
}}

function renderDetail(){{
  const f=findings.find(i=>i.finding_id===selectedId);
  const el=document.getElementById('detail');
  document.getElementById('selected-id').textContent=f?f.finding_id:'';
  if(!f){{el.innerHTML='<p class="empty">Select a finding.</p>';return}}
  const rv=reviews.get(f.finding_id),vl=validations.get(f.finding_id),gr=graphs.get(f.finding_id);
  el.innerHTML=`
    <h2>${{esc(f.title)}}</h2>
    <div class="grid2">
      <div class="field"><span>Severity</span><span class="badge sev-${{esc(f.severity)}}">${{esc(f.severity)}}</span></div>
      <div class="field"><span>Confidence</span><strong>${{esc(f.confidence)}}</strong></div>
      <div class="field"><span>Category</span><strong>${{esc(f.category)}}</strong></div>
      <div class="field"><span>Location</span><strong>${{esc(f.file_path)}}:${{f.line}}</strong></div>
    </div>
    <div class="section"><h3>Code Snippet</h3><pre>${{esc(f.snippet)}}</pre></div>
    <div class="section"><h3>Evidence</h3><p>${{esc(f.evidence)}}</p><p><strong>Recommendation:</strong>${{esc(f.recommendation)}}</p></div>
    ${{gr?`<div class="section"><h3>Evidence Obligation Graph</h3><div class="grid2"><div class="field"><span>Decision</span><strong>${{esc(gr.decision)}}</strong></div><div class="field"><span>Coverage</span><strong>${{Number(gr.coverage).toFixed(2)}}</strong></div></div><table><thead><tr><th>Node</th><th>Status</th><th>Source</th><th>Detail</th></tr></thead><tbody>${{(gr.nodes||[]).map(n=>`<tr><td>${{esc(n.label)}}</td><td>${{esc(n.status)}}</td><td>${{esc(n.source||'-')}}</td><td>${{esc(n.detail||'-')}}</td></tr>`).join('')}}</tbody></table></div>`:''}}
    ${{rv?`<div class="section"><h3>Review</h3><p><strong>${{esc(rv.reviewer)}}:</strong>${{esc(rv.rationale)}}</p>${{items(rv.evidence_chain)}}<h3>Validation Plan</h3>${{items(rv.validation_plan)}}</div>`:''}}
    ${{vl?`<div class="section"><h3>Validation</h3><p>${{esc(vl.summary)}}</p><h3>Steps</h3>${{items(vl.steps)}}<h3>Artifacts</h3>${{items(vl.artifacts)}}</div>`:''}}
  `;
}}

['search','severity','decision'].forEach(id=>document.getElementById(id).addEventListener('input',renderList));

renderDashboardMetrics();
renderAuditTable();
populateFilters();
renderList();
renderToolStatus();
</script>
</body>
</html>"""