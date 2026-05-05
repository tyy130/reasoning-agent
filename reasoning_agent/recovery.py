"""
Minimal recovery agent for the extracted repo.

The original source referenced a separate recovery module that was not present in
history. This fallback keeps the runtime importable and provides a conservative
non-fixable diagnosis when outer-loop recovery is triggered.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from pydantic import BaseModel


class ErrorCategory(str, Enum):
    UNKNOWN = "unknown"
    IMPORT = "import"
    ENVIRONMENT = "environment"
    TOOLING = "tooling"


class RecoveryDiagnosis(BaseModel):
    error_category: ErrorCategory = ErrorCategory.UNKNOWN
    is_fixable: bool = False
    explanation: str = "No automated recovery strategy is configured in this extracted repository."
    remediation_command: str | None = None


@dataclass
class _RecoveryResult:
    output: RecoveryDiagnosis


class _RecoveryAgent:
    async def run(self, prompt: str) -> _RecoveryResult:
        lowered = prompt.lower()
        category = ErrorCategory.UNKNOWN
        if "modulenotfounderror" in lowered or "importerror" in lowered:
            category = ErrorCategory.IMPORT
        elif "api key" in lowered or "environment" in lowered:
            category = ErrorCategory.ENVIRONMENT
        elif "tool" in lowered or "command" in lowered:
            category = ErrorCategory.TOOLING
        return _RecoveryResult(
            RecoveryDiagnosis(
                error_category=category,
                is_fixable=False,
                explanation="Fallback recovery agent classified the error but intentionally avoided speculative remediation.",
                remediation_command=None,
            )
        )


_recovery_agent = _RecoveryAgent()


def get_recovery_agent() -> _RecoveryAgent:
    return _recovery_agent
