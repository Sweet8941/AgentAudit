"""Run tool-type baselines (Semgrep, Bandit, Gitleaks, OSV) standalone.

Usage:
  python scripts/run_tool_baselines.py --target E:\\Code\\semester6\\AgentAudit\\test\\flask-main --tools semgrep,bandit
  python scripts/run_tool_baselines.py --manifest targets/evaluation-20.json --tools semgrep,gitleaks --limit 5
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def find_tool(name: str) -> str | None:
    import shutil
    found = shutil.which(name)
    if found:
        return found
    candidates = list((PROJECT_ROOT / "tools").glob(f"**/{name}.exe"))
    if candidates:
        return str(candidates[0])
    return None


def run_semgrep(target: str, output_dir: Path) -> dict:
    exe = find_tool("semgrep")
    if not exe:
        return {"tool": "semgrep", "status": "skipped", "reason": "not found"}
    output_file = output_dir / "semgrep-results.json"
    cmd = [exe, "scan", "--config", "auto", "--json", "--quiet", target]
    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    duration = time.time() - start
    findings_count = 0
    if result.stdout.strip():
        try:
            report = json.loads(result.stdout)
            findings_count = len(report.get("results", []))
            output_file.write_text(result.stdout, encoding="utf-8")
        except json.JSONDecodeError:
            pass
    return {"tool": "semgrep", "status": "completed", "duration_seconds": round(duration, 2), "findings_count": findings_count}


def run_bandit(target: str, output_dir: Path) -> dict:
    exe = find_tool("bandit")
    if not exe:
        return {"tool": "bandit", "status": "skipped", "reason": "not found"}
    cmd = [exe, "-r", target, "-f", "json", "-q"]
    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    duration = time.time() - start
    findings_count = 0
    if result.stdout.strip():
        try:
            report = json.loads(result.stdout)
            findings_count = len(report.get("results", []))
            output_file.write_text(result.stdout, encoding="utf-8")
        except json.JSONDecodeError:
            pass
    return {"tool": "bandit", "status": "completed", "duration_seconds": round(duration, 2), "findings_count": findings_count}


def run_gitleaks(target: str, output_dir: Path) -> dict:
    exe = find_tool("gitleaks")
    if not exe:
        return {"tool": "gitleaks", "status": "skipped", "reason": "not found"}
    output_file = output_dir / "gitleaks-results.json"
    cmd = [exe, "detect", "--source", target, "--no-git", "--report-format", "json", "--report-path", str(output_file), "--exit-code", "0"]
    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    duration = time.time() - start
    findings_count = 0
    if output_file.exists():
        try:
            report = json.loads(output_file.read_text(encoding="utf-8"))
            findings_count = len(report) if isinstance(report, list) else len(report.get("findings", []))
        except (json.JSONDecodeError, OSError):
            pass
    return {"tool": "gitleaks", "status": "completed", "duration_seconds": round(duration, 2), "findings_count": findings_count}


def run_osv(target: str, output_dir: Path) -> dict:
    exe = find_tool("osv-scanner")
    if not exe:
        return {"tool": "osv-scanner", "status": "skipped", "reason": "not found"}
    cmd = [exe, "--format", "json", "--recursive", target]
    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    duration = time.time() - start
    findings_count = 0
    if result.stdout.strip():
        try:
            report = json.loads(result.stdout)
            for res in report.get("results", []):
                findings_count += sum(len(p.get("vulnerabilities", [])) for p in res.get("packages", []))
            output_file = output_dir / "osv-results.json"
            output_file.write_text(result.stdout, encoding="utf-8")
        except (json.JSONDecodeError, OSError):
            pass
    return {"tool": "osv-scanner", "status": "completed", "duration_seconds": round(duration, 2), "findings_count": findings_count}


TOOL_RUNNERS = {
    "semgrep": run_semgrep,
    "bandit": run_bandit,
    "gitleaks": run_gitleaks,
    "osv": run_osv,
    "osv-scanner": run_osv,
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run tool-type baselines")
    parser.add_argument("--target", help="Single target path")
    parser.add_argument("--manifest", help="Path to evaluation-20.json")
    parser.add_argument("--tools", default="semgrep,gitleaks,osv", help="Comma-separated tool names")
    parser.add_argument("--limit", type=int, default=None, help="Limit number of targets")
    parser.add_argument("--out", default="experiments/results/baselines", help="Output base directory")
    args = parser.parse_args()

    tools = [t.strip() for t in args.tools.split(",") if t.strip() in TOOL_RUNNERS]

    targets = []
    if args.target:
        targets = [{"name": Path(args.target).name, "local_path": args.target}]
    elif args.manifest:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        targets = manifest.get("targets", [])
        if args.limit:
            targets = targets[:args.limit]
    else:
        print("Error: Provide --target or --manifest")
        return 1

    output_base = Path(args.out)
    results = {}

    for target in targets:
        name = target.get("name", "unknown")
        local_path = target.get("local_path", "")
        if not local_path or not Path(local_path).exists():
            print(f"[SKIP] {name}: path not found")
            continue

        project_results = []
        for tool_name in tools:
            print(f"[{tool_name.upper()}] {name}...", end=" ")
            tool_output_dir = output_base / tool_name / name.lower().replace(" ", "-")
            tool_output_dir.mkdir(parents=True, exist_ok=True)
            runner = TOOL_RUNNERS[tool_name]
            result = runner(local_path, tool_output_dir)
            project_results.append(result)
            print(f"{result.get('status')} {result.get('findings_count', 0)} findings {result.get('duration_seconds', 0)}s")

        results[name] = project_results

    summary_path = output_base / "tool-baselines-summary.json"
    summary_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSummary: {summary_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
