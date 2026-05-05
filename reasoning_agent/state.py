"""
State persistence for the reasoning agent.

Stores AgentState in JSON so runs can be resumed and tools can append Step records.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from .schemas import AgentState, LoopPhase, Step


@dataclass
class StateManager:
    path: Path
    state: AgentState | None = None

    def load_or_create(self, task: str) -> AgentState:
        if self.path.exists():
            self.state = AgentState.model_validate_json(self.path.read_text())
        else:
            self.state = AgentState(task=task)
            self._persist()
        return self.state

    def log_step(self, step: Step) -> None:
        if self.state is None:
            raise RuntimeError("StateManager must be initialized via load_or_create() before log_step().")
        self.state.steps.append(step)
        self.state.current_phase = step.phase
        self.state.updated_at = datetime.utcnow()
        self._persist()

    def mark_complete(self, final_result: str) -> None:
        if self.state is None:
            raise RuntimeError("StateManager must be initialized via load_or_create() before mark_complete().")
        self.state.completed = True
        self.state.final_result = final_result
        self.state.current_phase = LoopPhase.COMPLETE
        self.state.updated_at = datetime.utcnow()
        self._persist()

    def _persist(self) -> None:
        if self.state is None:
            raise RuntimeError("No state loaded to persist.")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.state.model_dump(mode="json"), indent=2))
