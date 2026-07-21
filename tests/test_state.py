"""Tests for persistent session state."""

import json
from datetime import timezone

from reasoning_agent.schemas import LoopPhase, Step
from reasoning_agent.state import StateManager


def test_state_updates_keep_aware_utc_timestamps(tmp_path):
    manager = StateManager(tmp_path / "agent_state.json")
    state = manager.load_or_create("test")

    manager.log_step(Step(phase=LoopPhase.PLAN))
    assert state.updated_at.tzinfo is timezone.utc

    manager.mark_complete("done")
    assert state.updated_at.tzinfo is timezone.utc

    reloaded = StateManager(manager.path).load_or_create("ignored")
    assert reloaded.created_at.tzinfo is not None
    assert reloaded.updated_at.tzinfo is not None


def test_load_normalizes_legacy_naive_timestamps(tmp_path):
    state_path = tmp_path / "agent_state.json"
    state_path.write_text(json.dumps({
        "session_id": "legacy",
        "task": "resume me",
        "steps": [{
            "step_id": "step-1",
            "phase": "plan",
            "timestamp": "2026-01-02T03:04:05",
            "notes": "",
        }],
        "current_phase": "plan",
        "created_at": "2026-01-02T03:04:05",
        "updated_at": "2026-01-02T03:05:06",
        "completed": False,
    }))

    state = StateManager(state_path).load_or_create("ignored")

    assert state.created_at.tzinfo is timezone.utc
    assert state.updated_at.tzinfo is timezone.utc
    assert state.steps[0].timestamp.tzinfo is timezone.utc
