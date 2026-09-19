from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

from agentaudit.process import run_managed_process


PLACEHOLDER_SHA = re.compile(r"(?:a1b2c3|b1c2d3|d8a4c0|e1f2a3|f1a2b3|a3a9bf)", re.I)


def verify_dataset(dataset_path: Path) -> dict[str, Any]:
    data = json.loads(dataset_path.read_text(encoding="utf-8"))
    entries: list[dict[str, Any]] = []
    for raw in data.get("vulnerabilities") or []:
        entries.append(_verify_entry(raw, dataset_path.parent))
    verified_count = sum(item["verified"] for item in entries)
    return {
        "dataset": str(dataset_path.resolve()),
        "declared_status": data.get("dataset_status", "missing"),
        "verified": bool(entries) and verified_count == len(entries),
        "verified_entries": verified_count,
        "total_entries": len(entries),
        "entries": entries,
    }


def _verify_entry(raw: dict[str, Any], dataset_dir: Path) -> dict[str, Any]:
    identifier = str(raw.get("id") or "unknown")
    problems: list[str] = []
    tag = str(raw.get("vulnerable_tag") or "")
    fix_commit = str(raw.get("fix_commit") or "")
    local_value = str(raw.get("local_path") or "")
    local_path = Path(local_value)
    if not local_path.is_absolute():
        local_path = (dataset_dir / local_path).resolve()

    for key in ("id", "repository_url", "vulnerable_tag", "fix_commit", "affected_files", "advisory_url"):
        if not raw.get(key):
            problems.append(f"missing {key}")
    if not re.fullmatch(r"[0-9a-fA-F]{40}", fix_commit):
        problems.append("fix_commit is not a 40-character SHA")
    elif PLACEHOLDER_SHA.search(fix_commit):
        problems.append("fix_commit looks like a placeholder")
    if not local_path.is_dir():
        problems.append(f"local_path does not exist: {local_path}")
        return _entry_result(identifier, local_path, tag, fix_commit, problems)
    if not (local_path / ".git").exists():
        problems.append("local_path is a source snapshot without .git history")
        return _entry_result(identifier, local_path, tag, fix_commit, problems)

    vulnerable_sha = _git_value(local_path, ["rev-parse", f"{tag}^{{commit}}"])
    fix_sha = _git_value(local_path, ["rev-parse", f"{fix_commit}^{{commit}}"])
    head_sha = _git_value(local_path, ["rev-parse", "HEAD"])
    if not vulnerable_sha:
        problems.append(f"vulnerable tag/commit is unavailable locally: {tag}")
    if not fix_sha:
        problems.append(f"fix commit is unavailable locally: {fix_commit}")
    if vulnerable_sha and fix_sha:
        ancestor = run_managed_process(
            ["git", "merge-base", "--is-ancestor", vulnerable_sha, fix_sha],
            30,
            cwd=local_path,
        )
        if ancestor.returncode != 0:
            problems.append("vulnerable revision is not an ancestor of the fix commit")
    if vulnerable_sha and head_sha != vulnerable_sha:
        problems.append(f"working tree HEAD {head_sha or 'unknown'} is not vulnerable revision {vulnerable_sha}")
    if vulnerable_sha:
        for affected_file in raw.get("affected_files") or []:
            exists = run_managed_process(
                ["git", "cat-file", "-e", f"{vulnerable_sha}:{affected_file}"],
                30,
                cwd=local_path,
            )
            if exists.returncode != 0:
                problems.append(f"affected file is absent at vulnerable revision: {affected_file}")

    dirty = run_managed_process(["git", "status", "--porcelain"], 30, cwd=local_path)
    if dirty.returncode == 0 and dirty.stdout.strip():
        problems.append("working tree has uncommitted changes")
    return _entry_result(identifier, local_path, vulnerable_sha or tag, fix_sha or fix_commit, problems)


def _git_value(root: Path, arguments: list[str]) -> str:
    completed = run_managed_process(["git", *arguments], 30, cwd=root)
    return completed.stdout.strip() if completed.returncode == 0 else ""


def _entry_result(identifier: str, root: Path, vulnerable_revision: str, fix_commit: str, problems: list[str]) -> dict[str, Any]:
    return {
        "id": identifier,
        "local_path": str(root),
        "vulnerable_revision": vulnerable_revision,
        "fix_commit": fix_commit,
        "verified": not problems,
        "problems": problems,
        "source_path_hash": hashlib.sha256(str(root).encode("utf-8")).hexdigest(),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify that every CVE target is an exact, reproducible Git revision.")
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--out", type=Path, default=Path("experiments/results/ground-truth-verification.json"))
    args = parser.parse_args(argv)
    report = verify_dataset(args.dataset)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Ground truth verified: {report['verified']}")
    print(f"Entries: {report['verified_entries']}/{report['total_entries']}")
    print(f"Report: {args.out}")
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
