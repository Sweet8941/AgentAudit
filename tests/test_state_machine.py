"""Tests for audit state machine and checkpoint/resume."""
import json
import tempfile
from pathlib import Path

from agentaudit.agents.state_machine import (
    AuditState,
    AuditStateMachine,
    CheckpointStore,
    VALID_STATES,
)


class TestAuditStateMachine:
    def test_initial_state_is_init(self):
        sm = AuditStateMachine()
        assert sm.stage == "INIT"

    def test_valid_forward_transition(self):
        sm = AuditStateMachine()
        sm.transition_to("RECON")
        assert sm.stage == "RECON"
        sm.transition_to("SCANNING")
        assert sm.stage == "SCANNING"

    def test_same_state_transition_is_ok(self):
        sm = AuditStateMachine()
        sm.transition_to("RECON")
        sm.transition_to("RECON")
        assert sm.stage == "RECON"

    def test_backward_transition_is_invalid(self):
        sm = AuditStateMachine()
        sm.transition_to("SCANNING")
        try:
            sm.transition_to("RECON")
            assert False, "Should have raised ValueError"
        except ValueError:
            pass

    def test_invalid_state_name(self):
        sm = AuditStateMachine()
        assert not sm.can_transition_to("INVALID_STATE")

    def test_completed_steps_recorded(self):
        sm = AuditStateMachine()
        sm.transition_to("RECON")
        sm.transition_to("SCANNING")
        assert "INIT" in sm.state.completed_steps
        assert "RECON" in sm.state.completed_steps

    def test_record_findings(self):
        sm = AuditStateMachine()
        sm.record_findings(["f1", "f2"])
        sm.record_findings(["f3", "f1"])
        assert sm.state.finding_ids == ["f1", "f2", "f3"]

    def test_checkpoint_data(self):
        sm = AuditStateMachine()
        sm.set_checkpoint_data("key1", "value1")
        assert sm.get_checkpoint_data("key1") == "value1"
        assert sm.get_checkpoint_data("missing", "default") == "default"

    def test_is_completed(self):
        sm = AuditStateMachine()
        assert not sm.is_completed
        sm.transition_to("COMPLETED")
        assert sm.is_completed


class TestCheckpointStore:
    def test_save_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            store = CheckpointStore(Path(td))
            state = AuditState(
                stage="SCANNING",
                target_path="/tmp/test",
                finding_ids=["f1", "f2"],
                completed_steps=["INIT", "RECON"],
                checkpoint_data={"key": "value"},
            )
            store.save(state)
            loaded = store.load()
            assert loaded is not None
            assert loaded.stage == "SCANNING"
            assert loaded.target_path == "/tmp/test"
            assert loaded.finding_ids == ["f1", "f2"]
            assert loaded.completed_steps == ["INIT", "RECON"]
            assert loaded.checkpoint_data == {"key": "value"}

    def test_load_nonexistent_returns_none(self):
        with tempfile.TemporaryDirectory() as td:
            store = CheckpointStore(Path(td))
            assert store.load() is None

    def test_exists(self):
        with tempfile.TemporaryDirectory() as td:
            store = CheckpointStore(Path(td))
            assert not store.exists()
            store.save(AuditState(stage="RECON"))
            assert store.exists()

    def test_load_corrupt_file_returns_none(self):
        with tempfile.TemporaryDirectory() as td:
            store = CheckpointStore(Path(td))
            (Path(td) / "audit_state.json").write_text("not valid json{{{", encoding="utf-8")
            assert store.load() is None

    def test_creates_directory(self):
        with tempfile.TemporaryDirectory() as td:
            nested = Path(td) / "deep" / "nested"
            store = CheckpointStore(nested)
            store.save(AuditState())
            assert nested.exists()
