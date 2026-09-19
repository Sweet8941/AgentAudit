from __future__ import annotations

import functools
import json
import http.server
import socketserver
from pathlib import Path
from typing import Any


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def serve_reports(report_dir: Path, host: str = "127.0.0.1", port: int = 8765) -> int:
    root = report_dir.expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    _write_dashboard(root)
    _write_report_index(root)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root))
    with ReusableTCPServer((host, port), handler) as httpd:
        print(f"Serving AgentAudit reports from {root}")
        print(f"Dashboard: http://{host}:{port}/dashboard.html")
        print(f"Report index: http://{host}:{port}/index.html")
        httpd.serve_forever()
    return 0


def _write_dashboard(root: Path) -> None:
    reports_data = _build_dashboard_data(root)
    from agentaudit.web_dashboard import render_dashboard_html
    html = render_dashboard_html(reports_data)
    (root / "dashboard.html").write_text(html, encoding="utf-8")


def _build_dashboard_data(root: Path) -> dict[str, Any]:
    audits: list[dict[str, Any]] = []

    for db_path in sorted(root.rglob("audit.db")):
        try:
            from agentaudit.storage import AuditStorage
            storage = AuditStorage(db_path)
            for a in storage.list_audits(limit=100):
                a["reports"] = _find_report_links(db_path.parent, a["id"])
                audits.append(a)
        except Exception:
            continue

    current_report = _load_latest_report(root)

    return {
        "audits": audits,
        "current_report": current_report,
        "tool_status": None,
    }


def _find_report_links(report_dir: Path, audit_id: str) -> dict[str, str]:
    reports: dict[str, str] = {}
    for ext in ["html", "json", "pdf"]:
        path = report_dir / f"audit-report.{ext}"
        if path.exists():
            reports[ext] = str(path.relative_to(report_dir.parent.parent).as_posix()) if report_dir.parent.parent != report_dir else path.name
    sarif = report_dir / "report.sarif"
    if sarif.exists():
        reports["sarif"] = str(sarif.name)
    return reports


def _load_latest_report(root: Path) -> dict[str, Any] | None:
    candidates = sorted(root.rglob("audit-report.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not candidates:
        return None
    try:
        return json.loads(candidates[0].read_text(encoding="utf-8"))
    except Exception:
        return None


def _write_report_index(root: Path) -> None:
    reports = _discover_reports(root)
    rows = "\n".join(
        f"<tr><td>{_html(kind)}</td><td>{_html(name)}</td><td><a href=\"{_html(path)}\">Open</a></td></tr>"
        for kind, name, path in reports
    )
    if not rows:
        rows = "<tr><td colspan=\"3\">No reports yet. Run scan or batch first.</td></tr>"
    (root / "index.html").write_text(
        f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AgentAudit Reports</title>
  <style>
    body {{ margin: 0; background: #f6f7f9; color: #1d252d; font: 14px/1.55 "Segoe UI", "Microsoft YaHei", Arial, sans-serif; }}
    header {{ background: #202a33; color: #fff; padding: 22px 28px; border-bottom: 4px solid #116a7b; }}
    main {{ max-width: 1120px; margin: 0 auto; padding: 22px; }}
    h1 {{ margin: 0; font-size: 24px; }}
    p {{ color: #607080; }}
    a {{ color: #116a7b; font-weight: 700; }}
    table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #d9e0e7; border-radius: 8px; overflow: hidden; box-shadow: 0 12px 30px rgba(29,37,45,.08); }}
    th, td {{ padding: 11px; border-bottom: 1px solid #d9e0e7; text-align: left; }}
    th {{ background: #f0f3f6; color: #607080; }}
  </style>
</head>
<body>
  <header><h1>AgentAudit Reports</h1></header>
  <main>
    <p><a href="dashboard.html">Open Dashboard</a> | Static report list below:</p>
    <table>
      <thead><tr><th>Type</th><th>Name</th><th>Link</th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </main>
</body>
</html>
""",
        encoding="utf-8",
    )


def _discover_reports(root: Path) -> list[tuple[str, str, str]]:
    reports: list[tuple[str, str, str]] = []
    for path in sorted(root.rglob("*.html")):
        if path.name in ("index.html", "dashboard.html"):
            continue
        relative = path.relative_to(root).as_posix()
        if path.name == "batch-report.html":
            kind = "Batch"
            name = path.parent.name or "reports"
        elif path.name == "audit-report.html":
            kind = "Project"
            name = path.parent.name
        else:
            kind = "HTML"
            name = path.stem
        reports.append((kind, name, relative))
    return reports


def _html(value: str) -> str:
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )
