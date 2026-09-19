from __future__ import annotations

import argparse
import json
from pathlib import Path


def _verify(root: Path, checks: list[dict[str, object]], role: str) -> list[str]:
    evidence: list[str] = []
    for check in checks:
        relative = str(check["path"])
        path = root / relative
        if check.get("missing"):
            if path.exists():
                raise AssertionError(f"{role}: expected missing file: {relative}")
            evidence.append(f"{role}: missing as expected: {relative}")
            continue
        if not path.is_file():
            raise AssertionError(f"{role}: required file is missing: {relative}")
        text = path.read_text(encoding="utf-8", errors="replace")
        present = check.get("present")
        absent = check.get("absent")
        if present is not None and str(present) not in text:
            raise AssertionError(f"{role}: marker not found in {relative}: {present}")
        if absent is not None and str(absent) in text:
            raise AssertionError(f"{role}: forbidden marker found in {relative}: {absent}")
        evidence.append(f"{role}: marker check passed: {relative}")
    return evidence


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a vulnerable/patched source pair.")
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--pair", required=True)
    parser.add_argument("--vulnerable-root", type=Path, required=True)
    parser.add_argument("--patched-root", type=Path, required=True)
    args = parser.parse_args()

    data = json.loads(args.manifest.read_text(encoding="utf-8"))
    pair = next(
        (item for item in data["pairs"] if item["pair_id"] == args.pair),
        None,
    )
    if pair is None:
        raise SystemExit(f"Unknown pair: {args.pair}")

    evidence = [
        *_verify(args.vulnerable_root, pair["vulnerable"], "vulnerable"),
        *_verify(args.patched_root, pair["patched"], "patched"),
    ]
    print(json.dumps(
        {
            "pair_id": args.pair,
            "status": "passed",
            "oracle": "containerized-patch-boundary",
            "evidence": evidence,
            "limitation": (
                "This proves the official source pair crosses the security patch boundary. "
                "It is not a network exploit or runtime vulnerability confirmation."
            ),
        },
        ensure_ascii=False,
        indent=2,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
