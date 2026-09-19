from __future__ import annotations

import json
from dataclasses import asdict

import agentaudit.batch as batch
from agentaudit.batch import BatchTargetResult, run_batch


def _write_manifest(tmp_path):
    manifest = tmp_path / "targets.json"
    manifest.write_text(
        json.dumps(
            {
                "targets": [
                    {"name": "sample project", "local_path": "sample-project"},
                    {"name": "second project", "local_path": "second-project"},
                ]
            }
        ),
        encoding="utf-8",
    )
    return manifest


def _result(name: str) -> BatchTargetResult:
    return BatchTargetResult(
        name=name,
        status="scanned",
        message="Scan completed.",
        url="",
        local_path=name,
        findings=1,
        evidence_graphs=1,
    )


def test_run_batch_skips_completed_target_without_rescanning(tmp_path, monkeypatch):
    manifest = _write_manifest(tmp_path)
    calls: list[str] = []

    def fake_run_target(target, *args, **kwargs):
        calls.append(target.name)
        return _result(target.name)

    monkeypatch.setattr(batch, "_run_target", fake_run_target)

    result = run_batch(
        manifest_path=manifest,
        output_dir=tmp_path / "out",
        completed_target_slugs={"sample-project"},
    )

    assert calls == ["second project"]
    assert result.total_targets == 2
    assert result.target_results[0].status == "skipped"
    assert result.target_results[1].status == "scanned"

def test_run_batch_aggregates_persisted_completed_target(tmp_path, monkeypatch):
    manifest = _write_manifest(tmp_path)
    output_dir = tmp_path / "out"
    persisted = _result("sample project")
    persisted_path = output_dir / "targets" / "sample-project" / "target-result.json"
    persisted_path.parent.mkdir(parents=True)
    persisted_path.write_text(
        json.dumps(asdict(persisted)),
        encoding="utf-8",
    )
    calls: list[str] = []

    def fake_run_target(target, *args, **kwargs):
        calls.append(target.name)
        return _result(target.name)

    monkeypatch.setattr(batch, "_run_target", fake_run_target)

    result = run_batch(
        manifest_path=manifest,
        output_dir=output_dir,
        completed_target_slugs={"sample-project"},
    )

    assert calls == ["second project"]
    assert result.scanned_targets == 2
    assert result.skipped_targets == 0
    assert result.total_findings == 2
    assert [item.status for item in result.target_results] == ["scanned", "scanned"]

def test_run_batch_rebuilds_completed_target_from_audit_report(tmp_path, monkeypatch):
    manifest = _write_manifest(tmp_path)
    output_dir = tmp_path / "out"
    target_dir = output_dir / "targets" / "sample-project"
    target_dir.mkdir(parents=True)
    skipped = BatchTargetResult(
        name="sample project",
        status="skipped",
        message="Target already completed in an earlier campaign segment.",
        url="",
        local_path="sample-project",
        report_dir=str(target_dir),
    )
    (target_dir / "target-result.json").write_text(
        json.dumps(asdict(skipped)),
        encoding="utf-8",
    )
    (target_dir / "audit-report.json").write_text(
        json.dumps(
            {
                "repository": {
                    "root": "sample-project",
                    "source_file_count": 3,
                },
                "findings": [{"severity": "High"}],
                "reviews": [{}],
                "validations": [{}],
                "scanner_runs": [
                    {
                        "name": "semgrep",
                        "status": "completed",
                        "findings_count": 1,
                    }
                ],
                "evidence_graphs": [{"decision": "Verified"}],
                "iterations": [{}],
                "search_results": [{}],
                "agent_steps": [{"action": "static_scan"}],
                "llm_budget": {"total_calls": 2, "total_cost_cny": 0.1},
            }
        ),
        encoding="utf-8",
    )
    (target_dir / "audit-report.md").write_text("# report\n", encoding="utf-8")
    (target_dir / "audit-report.html").write_text("<h1>report</h1>\n", encoding="utf-8")
    calls: list[str] = []

    def fake_run_target(target, *args, **kwargs):
        calls.append(target.name)
        return _result(target.name)

    monkeypatch.setattr(batch, "_run_target", fake_run_target)

    result = run_batch(
        manifest_path=manifest,
        output_dir=output_dir,
        completed_target_slugs={"sample-project"},
    )

    rebuilt = result.target_results[0]
    assert calls == ["second project"]
    assert rebuilt.status == "scanned"
    assert rebuilt.source_files == 3
    assert rebuilt.findings == 1
    assert rebuilt.scanner_statuses == {"semgrep": "completed"}
    assert rebuilt.verified_or_confirmed == 1
    assert rebuilt.llm_calls == 2
    assert result.scanned_targets == 2
    assert result.skipped_targets == 0


def test_pause_is_checked_only_after_target_result_is_persisted(tmp_path, monkeypatch):
    manifest = _write_manifest(tmp_path)
    observed: list[str] = []

    monkeypatch.setattr(
        batch,
        "_run_target",
        lambda target, *args, **kwargs: _result(target.name),
    )

    result = run_batch(
        manifest_path=manifest,
        output_dir=tmp_path / "out",
        should_pause=lambda: len(observed) == 1,
        on_target_result=lambda item: observed.append(item.name),
    )

    target_result = (
        tmp_path
        / "out"
        / "targets"
        / "sample-project"
        / "target-result.json"
    )
    partial_report = tmp_path / "out" / "batch-report.json"

    assert observed == ["sample project"]
    assert target_result.exists()
    assert json.loads(target_result.read_text(encoding="utf-8"))["status"] == "scanned"
    assert partial_report.exists()
    assert result.total_targets == 2
    assert result.scanned_targets == 1


def test_target_callback_runs_after_result_file_exists(tmp_path, monkeypatch):
    manifest = _write_manifest(tmp_path)
    output_dir = tmp_path / "out"
    callback_checks: list[bool] = []

    monkeypatch.setattr(
        batch,
        "_run_target",
        lambda target, *args, **kwargs: _result(target.name),
    )

    run_batch(
        manifest_path=manifest,
        output_dir=output_dir,
        should_pause=lambda: bool(callback_checks),
        on_target_result=lambda item: callback_checks.append(
            (
                output_dir
                / "targets"
                / batch._slugify(item.name)
                / "target-result.json"
            ).exists()
        ),
    )

    assert callback_checks == [True]


def test_target_start_callback_runs_before_scan(tmp_path, monkeypatch):
    manifest = _write_manifest(tmp_path)
    events: list[str] = []

    def fake_run_target(target, *args, **kwargs):
        events.append(f"scan:{target.name}")
        return _result(target.name)

    monkeypatch.setattr(batch, "_run_target", fake_run_target)

    run_batch(
        manifest_path=manifest,
        output_dir=tmp_path / "out",
        should_pause=lambda: "scan:sample project" in events,
        on_target_start=lambda target: events.append(f"start:{target.name}"),
    )

    assert events == ["start:sample project", "scan:sample project"]
