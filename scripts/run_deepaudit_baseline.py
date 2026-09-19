"""Run DeepAudit baseline scans for comparison with AgentAudit.

Usage:
  python scripts/run_deepaudit_baseline.py --target E:\\Code\\semester6\\AgentAudit\\test\\flask-main
  python scripts/run_deepaudit_baseline.py --manifest targets/evaluation-20.json --limit 3
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DEEPAUDIT_API = "http://localhost:8000"
DEEPAUDIT_FRONTEND = "http://localhost:3000"


def check_deepaudit_health() -> bool:
    try:
        with urllib.request.urlopen(f"{DEEPAUDIT_API}/docs", timeout=5) as resp:
            return resp.status == 200
    except (urllib.error.URLError, OSError):
        return False


def create_deepaudit_task(target_path: str, project_name: str = "") -> dict | None:
    url = f"{DEEPAUDIT_API}/api/v1/audits"
    body = json.dumps({
        "project_name": project_name or Path(target_path).name,
        "source_path": target_path,
        "scan_type": "full",
    }).encode("utf-8")
    request = urllib.request.Request(url, data=body, method="POST", headers={
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(request, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, OSError) as exc:
        print(f"  Error creating DeepAudit task: {exc}")
        return None


def wait_for_deepaudit_task(task_id: str, timeout: int = 600) -> dict | None:
    url = f"{DEEPAUDIT_API}/api/v1/audits/{task_id}"
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=10) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                status = data.get("status", "")
                if status in ("completed", "done", "finished"):
                    return data
                if status in ("failed", "error"):
                    print(f"  DeepAudit task failed: {data}")
                    return data
        except (urllib.error.URLError, OSError):
            pass
        time.sleep(10)
    print(f"  DeepAudit task timed out after {timeout}s")
    return None


def run_single_baseline(target_path: str, project_name: str = "") -> dict:
    if not check_deepaudit_health():
        return {"project": project_name, "status": "failed", "reason": "DeepAudit API not reachable"}

    print(f"  Creating DeepAudit task for {project_name}...")
    task = create_deepaudit_task(target_path, project_name)
    if not task:
        return {"project": project_name, "status": "failed", "reason": "Could not create DeepAudit task"}

    task_id = task.get("id", task.get("audit_id", "unknown"))
    print(f"  Waiting for task {task_id}...")
    start = time.time()
    result = wait_for_deepaudit_task(str(task_id))
    duration = time.time() - start

    if result is None:
        return {"project": project_name, "status": "timeout", "duration_seconds": round(duration, 2)}

    vulnerabilities = result.get("vulnerabilities", result.get("findings", []))
    return {
        "project": project_name,
        "status": "completed",
        "duration_seconds": round(duration, 2),
        "findings_count": len(vulnerabilities),
        "deepaudit_task_id": str(task_id),
        "deepaudit_result_keys": list(result.keys()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run DeepAudit baseline")
    parser.add_argument("--target", help="Single target path")
    parser.add_argument("--manifest", help="Path to evaluation-20.json")
    parser.add_argument("--limit", type=int, default=None, help="Limit number of targets")
    parser.add_argument("--out", default="experiments/results/baselines/deepaudit", help="Output directory")
    args = parser.parse_args()

    if not check_deepaudit_health():
        print("Error: DeepAudit is not running. Start it with:")
        print("  cd /path/to/DeepAudit && docker compose up -d")
        return 1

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

    output_dir = Path(args.out)
    output_dir.mkdir(parents=True, exist_ok=True)

    results = []
    for target in targets:
        name = target.get("name", "unknown")
        local_path = target.get("local_path", "")
        if not local_path or not Path(local_path).exists():
            print(f"[SKIP] {name}: path not found")
            results.append({"project": name, "status": "skipped"})
            continue

        print(f"[DEEPAUDIT] {name}...")
        result = run_single_baseline(local_path, name)
        results.append(result)
        print(f"  -> {result.get('status')}, {result.get('findings_count', 0)} findings, {result.get('duration_seconds', 0)}s")

    summary_path = output_dir / "summary.json"
    summary_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSummary: {summary_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
