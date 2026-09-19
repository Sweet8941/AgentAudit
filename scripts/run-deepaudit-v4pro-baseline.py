#!/usr/bin/env python3
"""Run DeepAudit baseline for 3-project 6-target pairs via API."""
import os, sys, time, json, requests, zipfile, tempfile, shutil
from pathlib import Path

BASE = "http://localhost:8000/api/v1"
ROOT = Path(os.environ.get(
    "AGENTAUDIT_ROOT",
    "/mnt/e/Code/semester6/AgentAudit/1/AgentAudit",
))
RUN_ID = os.environ.get("RUN_ID", time.strftime("%Y%m%d-%H%M%S"))
MODEL = os.environ.get("BASELINE_MODEL", "deepseek-v4-pro")

ZIPS_DIR = ROOT / "datasets" / "ground-truth" / "baseline-zips"
OUT_DIR = (
    ROOT
    / "experiments"
    / "results"
    / "baselines"
    / "deepaudit-v4pro"
    / RUN_ID
)
POLL_INTERVAL = 15
MAX_WAIT = 7200  # 2 hours per target

TARGETS = [
    {"name": "Django-4.0.3-vulnerable", "zip": "django-4.0.3-vulnerable.zip", "pair": "django", "role": "vulnerable"},
    {"name": "Django-4.0.4-patched",    "zip": "django-4.0.4-patched.zip",    "pair": "django", "role": "patched"},
    {"name": "Express-4.19.1-vulnerable","zip": "express-4.19.1-vulnerable.zip","pair": "express","role": "vulnerable"},
    {"name": "Express-4.19.2-patched",   "zip": "express-4.19.2-patched.zip",  "pair": "express","role": "patched"},
    {"name": "Gogs-0.13.3-vulnerable",   "zip": "gogs-0.13.3-vulnerable.zip",  "pair": "gogs",   "role": "vulnerable"},
    {"name": "Gogs-0.13.4-patched",      "zip": "gogs-0.13.4-patched.zip",     "pair": "gogs",   "role": "patched"},
]

def login():
    r = requests.post(f"{BASE}/auth/login", data={"username": "demo@example.com", "password": "demo123"})
    r.raise_for_status()
    return r.json()["access_token"]

def create_project(token, name):
    r = requests.post(f"{BASE}/projects/", headers=auth(token),
                      json={"name": name, "description": f"Baseline target: {name}", "source_type": "zip"})
    r.raise_for_status()
    return r.json()["id"]

def upload_zip(token, project_id, zip_path):
    with open(zip_path, "rb") as f:
        r = requests.post(f"{BASE}/projects/{project_id}/zip", headers=auth(token),
                          files={"file": (os.path.basename(zip_path), f, "application/zip")})
    r.raise_for_status()
    return r.json()

def start_agent_task(token, project_id):
    r = requests.post(f"{BASE}/agent-tasks/", headers=auth(token),
                      json={"project_id": project_id, "mode": "multi_agent"})
    r.raise_for_status()
    return r.json()["id"]

def poll_task(token, task_id):
    start = time.time()
    while time.time() - start < MAX_WAIT:
        r = requests.get(f"{BASE}/agent-tasks/{task_id}", headers=auth(token))
        if r.status_code != 200:
            print(f"  [WARN] poll status {r.status_code}")
            time.sleep(POLL_INTERVAL)
            continue
        data = r.json()
        status = data.get("status", "unknown")
        elapsed = int(time.time() - start)
        print(f"  [{elapsed}s] status={status}", flush=True)
        if status in ("completed", "failed", "cancelled"):
            return data
        time.sleep(POLL_INTERVAL)
    return {"status": "timeout"}

def get_report(token, task_id):
    r = requests.get(f"{BASE}/agent-tasks/{task_id}/report", headers=auth(token))
    if r.status_code == 200:
        return r.text  # Markdown format
    return None

def get_findings(token, task_id):
    r = requests.get(f"{BASE}/agent-tasks/{task_id}/findings", headers=auth(token))
    if r.status_code == 200:
        return r.json()
    return []

def get_summary(token, task_id):
    r = requests.get(f"{BASE}/agent-tasks/{task_id}/summary", headers=auth(token))
    if r.status_code == 200:
        return r.json()
    return {}

def auth(token):
    return {"Authorization": f"Bearer {token}"}

def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    token = login()
    print(f"Logged in, token: {token[:20]}...")

    run_config = {
        "run_id": RUN_ID,
        "system": "DeepAudit",
        "provider": "DeepSeek official",
        "base_url": "https://api.deepseek.com",
        "model": MODEL,
        "mode": "multi_agent",
        "target_count": len(TARGETS),
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    with open(OUT_DIR / "run-config.json", "w", encoding="utf-8") as f:
        json.dump(run_config, f, ensure_ascii=False, indent=2)

    results = []
    for t in TARGETS:
        zip_path = ZIPS_DIR / t["zip"]
        if not zip_path.exists():
            print(f"SKIP {t['name']}: ZIP not found at {zip_path}")
            continue

        print(f"\n{'='*60}")
        print(f"Processing: {t['name']} ({t['role']})")
        print(f"{'='*60}")

        # 1. Create project
        print("  Creating project...")
        project_id = create_project(token, t["name"])
        print(f"  Project ID: {project_id}")

        # 2. Upload ZIP
        print(f"  Uploading ZIP ({zip_path.stat().st_size / 1024 / 1024:.1f} MB)...")
        upload_zip(token, project_id, str(zip_path))
        print("  ZIP uploaded")

        # 3. Start agent task
        print("  Starting multi-agent audit task...")
        task_id = start_agent_task(token, project_id)
        print(f"  Task ID: {task_id}")

        # 4. Poll until done
        print("  Waiting for completion...")
        task_result = poll_task(token, task_id)
        final_status = task_result.get("status", "unknown")
        print(f"  Final status: {final_status}")

        # 5. Get report, findings and summary
        report_md = get_report(token, task_id)
        findings = get_findings(token, task_id)
        summary = get_summary(token, task_id)

        # 6. Save output
        target_out = OUT_DIR / t["name"]
        target_out.mkdir(parents=True, exist_ok=True)

        result = {
            "target": t["name"],
            "pair": t["pair"],
            "role": t["role"],
            "project_id": project_id,
            "task_id": task_id,
            "status": final_status,
            "findings_count": len(findings) if isinstance(findings, list) else 0,
            "summary": summary,
        }

        if report_md:
            with open(target_out / "report.md", "w", encoding="utf-8") as f:
                f.write(report_md)
            result["has_report"] = True
        else:
            result["has_report"] = False

        with open(target_out / "findings.json", "w", encoding="utf-8") as f:
            json.dump(
                findings if isinstance(findings, list) else [],
                f,
                ensure_ascii=False,
                indent=2,
            )

        if summary:
            with open(target_out / "summary.json", "w", encoding="utf-8") as f:
                json.dump(summary, f, ensure_ascii=False, indent=2)

        with open(target_out / "result.json", "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        results.append(result)
        print(f"  Saved to {target_out}")

    # Summary
    summary_path = OUT_DIR / "baseline-summary.json"
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump({"system": "DeepAudit", "model": MODEL, "provider": "DeepSeek official",
                    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"), "results": results}, f, ensure_ascii=False, indent=2)
    print(f"\nSummary saved to {summary_path}")
    for r in results:
        print(f"  {r['target']}: {r['status']} ({r['findings_count']} findings)")

if __name__ == "__main__":
    main()
