"""Run AgentAudit evaluation experiments for the course project.

Three experiment groups:
  - fast-20: 20 projects, rules+semgrep+gitleaks+osv+pip-audit
  - deep-5: 5 projects, rules+semgrep+codeql/joern (by language)+LLM+RAG
  - runtime-3: 3 projects, rules+semgrep+runtime-execute

Plus tool baselines for comparison.

Usage:
  python scripts/run_evaluation.py fast-20 [--limit N]
  python scripts/run_evaluation.py deep-5
  python scripts/run_evaluation.py runtime-3
  python scripts/run_evaluation.py tool-baselines
  python scripts/run_evaluation.py all
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = PROJECT_ROOT / "datasets" / "batch_manifest_20.json"
RESULTS_DIR = PROJECT_ROOT / "experiments" / "results"

DEEP_5_PROJECTS = ["MacCMS v10", "Django", "Express", "OpenVPN", "Gogs"]
RUNTIME_3_PROJECTS = ["Flask", "Express", "MacCMS v10"]

# Scanner selection by language
CODEQL_LANGUAGES = {"Python", "JavaScript", "TypeScript", "Java", "C", "C++", "C/C++"}
JOERN_LANGUAGES = {"C", "C++", "C/C++", "Java", "PHP"}

SCAN_TIMEOUT = 1800  # 30 minutes per project


def load_manifest() -> list[dict]:
    if not MANIFEST_PATH.exists():
        print(f"Error: Manifest not found at {MANIFEST_PATH}")
        sys.exit(1)
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8")).get("targets", [])


def _scanners_for_language(primary_language: str, base_scanners: list[str], mode: str) -> list[str]:
    """Select additional scanners based on project language."""
    scanners = list(base_scanners)
    if mode == "deep":
        if primary_language in CODEQL_LANGUAGES:
            if "codeql" not in scanners:
                scanners.append("codeql")
        if primary_language in JOERN_LANGUAGES:
            if "joern" not in scanners:
                scanners.append("joern")
    return scanners


def run_agentaudit_scan(
    target_path: str,
    output_dir: Path,
    scanners: list[str],
    mode: str = "standard",
    review: bool = True,
    validate: bool = True,
    llm: bool = False,
    llm_profile: str | None = None,
    llm_rounds: int = 1,
    llm_top_n: int = 5,
    runtime_execute: bool = False,
    primary_language: str = "",
) -> dict:
    cmd = [
        sys.executable, "-m", "agentaudit", "scan",
        target_path,
        "--out", str(output_dir),
        "--mode", mode,
    ]

    # Select scanners based on language for deep mode
    effective_scanners = _scanners_for_language(primary_language, scanners, mode)
    for scanner in effective_scanners:
        cmd.extend(["--scanner", scanner])

    if review:
        cmd.append("--review")
    if validate:
        cmd.append("--validate")
    if llm:
        cmd.append("--llm")
        if llm_profile:
            cmd.extend(["--llm-profile", llm_profile])
        cmd.extend(["--llm-rounds", str(llm_rounds)])
        cmd.extend(["--llm-top-n", str(llm_top_n)])
    if runtime_execute:
        cmd.append("--runtime-execute")

    start = time.time()
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=SCAN_TIMEOUT,
        )
        status = "completed" if result.returncode == 0 else "failed"
        stderr_tail = (result.stderr or "")[-1000:]
    except subprocess.TimeoutExpired:
        duration = time.time() - start
        return {
            "command": " ".join(cmd),
            "exit_code": -1,
            "duration_seconds": round(duration, 2),
            "findings_count": 0,
            "stdout_tail": "",
            "stderr_tail": "TIMEOUT: Scan exceeded 1800s limit",
            "status": "timeout",
        }

    duration = time.time() - start
    report_json = output_dir / "audit-report.json"
    findings_count = 0
    if report_json.exists():
        try:
            report_data = json.loads(report_json.read_text(encoding="utf-8"))
            findings_count = len(report_data.get("findings", []))
        except (json.JSONDecodeError, OSError):
            pass

    return {
        "command": " ".join(cmd),
        "exit_code": result.returncode,
        "duration_seconds": round(duration, 2),
        "findings_count": findings_count,
        "stdout_tail": (result.stdout or "")[-1000:],
        "stderr_tail": stderr_tail,
        "status": status,
    }


def run_fast_20(limit: int | None = None) -> None:
    targets = load_manifest()
    if limit:
        targets = targets[:limit]

    output_dir = RESULTS_DIR / "fast-20"
    output_dir.mkdir(parents=True, exist_ok=True)

    scanners = ["rules", "semgrep", "gitleaks", "osv", "pip-audit"]
    results = []

    for target in targets:
        name = target["name"]
        local_path = target.get("local_path", "")
        if not local_path or not Path(local_path).exists():
            print(f"[SKIP] {name}: local_path not found ({local_path})")
            results.append({"project": name, "status": "skipped", "reason": "local_path not found"})
            continue

        print(f"[SCAN] {name}...")
        project_output = output_dir / name.lower().replace(" ", "-")
        result = run_agentaudit_scan(
            target_path=local_path,
            output_dir=project_output,
            scanners=scanners,
            mode="fast",
            review=False,
            validate=False,
            primary_language=target.get("primary_language", ""),
        )
        result["project"] = name
        results.append(result)
        print(f"  -> {result['status']}, {result['findings_count']} findings, {result['duration_seconds']}s")

    summary_path = output_dir / "summary.json"
    summary_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSummary written to {summary_path}")
    print(f"Completed: {sum(1 for r in results if r['status'] == 'completed')}/{len(results)}")


def run_deep_5() -> None:
    targets = load_manifest()
    deep_targets = [t for t in targets if t["name"] in DEEP_5_PROJECTS]

    output_dir = RESULTS_DIR / "deep-5"
    output_dir.mkdir(parents=True, exist_ok=True)

    base_scanners = ["rules", "semgrep"]
    results = []

    for target in deep_targets:
        name = target["name"]
        local_path = target.get("local_path", "")
        primary_language = target.get("primary_language", "")
        if not local_path or not Path(local_path).exists():
            print(f"[SKIP] {name}: local_path not found")
            results.append({"project": name, "status": "skipped", "reason": "local_path not found"})
            continue

        print(f"[DEEP SCAN] {name} (language={primary_language})...")
        project_output = output_dir / name.lower().replace(" ", "-")
        result = run_agentaudit_scan(
            target_path=local_path,
            output_dir=project_output,
            scanners=base_scanners,
            mode="deep",
            review=True,
            validate=True,
            llm=True,
            llm_profile="xfyun",
            llm_rounds=3,
            llm_top_n=5,
            primary_language=primary_language,
        )
        result["project"] = name
        result["primary_language"] = primary_language
        results.append(result)
        print(f"  -> {result['status']}, {result['findings_count']} findings, {result['duration_seconds']}s")

    summary_path = output_dir / "summary.json"
    summary_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSummary written to {summary_path}")


def run_runtime_3() -> None:
    targets = load_manifest()
    runtime_targets = [t for t in targets if t["name"] in RUNTIME_3_PROJECTS]

    output_dir = RESULTS_DIR / "runtime-3"
    output_dir.mkdir(parents=True, exist_ok=True)

    scanners = ["rules", "semgrep"]
    results = []

    for target in runtime_targets:
        name = target["name"]
        local_path = target.get("local_path", "")
        if not local_path or not Path(local_path).exists():
            print(f"[SKIP] {name}: local_path not found")
            results.append({"project": name, "status": "skipped", "reason": "local_path not found"})
            continue

        print(f"[RUNTIME] {name}...")
        project_output = output_dir / name.lower().replace(" ", "-")
        result = run_agentaudit_scan(
            target_path=local_path,
            output_dir=project_output,
            scanners=scanners,
            mode="standard",
            review=True,
            validate=True,
            runtime_execute=True,
            primary_language=target.get("primary_language", ""),
        )
        result["project"] = name
        results.append(result)
        print(f"  -> {result['status']}, {result['findings_count']} findings, {result['duration_seconds']}s")

    summary_path = output_dir / "summary.json"
    summary_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSummary written to {summary_path}")


def run_tool_baselines() -> None:
    """Run standalone tool baselines (Semgrep, Bandit, Gitleaks, OSV) for fair comparison."""
    targets = load_manifest()
    output_dir = RESULTS_DIR / "tool-baselines"
    output_dir.mkdir(parents=True, exist_ok=True)

    tool_commands = {
        "semgrep": {
            "cmd": ["semgrep", "scan", "--config", "auto", "--json", "--quiet"],
            "language_filter": None,  # runs on all
            "timeout": 300,
        },
        "bandit": {
            "cmd": ["bandit", "-r", "-f", "json", "-q"],
            "language_filter": {"Python"},
            "timeout": 180,
        },
        "gitleaks": {
            "cmd": ["gitleaks", "detect", "--no-git", "--redact", "--report-format", "json"],
            "language_filter": None,
            "timeout": 180,
        },
        "osv-scanner": {
            "cmd": ["osv-scanner", "--format", "json", "--recursive"],
            "language_filter": None,
            "timeout": 240,
        },
    }

    all_results = {}

    for tool_name, tool_cfg in tool_commands.items():
        print(f"\n=== Running {tool_name} baseline ===")
        tool_results = []

        for target in targets:
            name = target["name"]
            local_path = target.get("local_path", "")
            primary_language = target.get("primary_language", "")

            if not local_path or not Path(local_path).exists():
                tool_results.append({"project": name, "status": "skipped"})
                continue

            # Skip if language doesn't match
            if tool_cfg["language_filter"] and primary_language not in tool_cfg["language_filter"]:
                tool_results.append({"project": name, "status": "skipped", "reason": f"language={primary_language} not supported"})
                continue

            cmd = tool_cfg["cmd"] + [local_path]
            print(f"  [{tool_name}] {name}...")
            start = time.time()
            try:
                result = subprocess.run(
                    cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                    timeout=tool_cfg["timeout"],
                )
                duration = time.time() - start
                tool_results.append({
                    "project": name,
                    "status": "completed" if result.returncode in (0, 1) else "failed",
                    "duration_seconds": round(duration, 2),
                    "exit_code": result.returncode,
                })
            except subprocess.TimeoutExpired:
                tool_results.append({"project": name, "status": "timeout"})

        all_results[tool_name] = tool_results

    summary_path = output_dir / "baseline_summary.json"
    summary_path.write_text(json.dumps(all_results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nBaseline summary written to {summary_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run AgentAudit evaluation experiments")
    parser.add_argument(
        "group",
        choices=["fast-20", "deep-5", "runtime-3", "tool-baselines", "all"],
        help="Experiment group to run",
    )
    parser.add_argument("--limit", type=int, default=None, help="Limit number of targets (fast-20 only)")
    args = parser.parse_args()

    if args.group in ("fast-20", "all"):
        run_fast_20(limit=args.limit)
    if args.group in ("deep-5", "all"):
        run_deep_5()
    if args.group in ("runtime-3", "all"):
        run_runtime_3()
    if args.group in ("tool-baselines", "all"):
        run_tool_baselines()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
