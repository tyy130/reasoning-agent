"""
Core local tools for the reasoning agent.

These implementations are intentionally small and self-contained so the extracted
repo can run without relying on missing external project files.
"""
from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path

from pydantic_ai import RunContext

from .deps import AgentDeps
from .schemas import (
    ActionType,
    LoopPhase,
    QueryInput,
    QueryOutput,
    ReadInput,
    ReadOutput,
    ShellInput,
    ShellOutput,
    Step,
    WriteInput,
    WriteOutput,
)


@dataclass
class NeedsHumanClarification(Exception):
    question: str

    def __str__(self) -> str:
        return self.question


def _meaningful_word_count(text: str) -> int:
    return len([w for w in text.strip().split() if any(ch.isalnum() for ch in w)])


async def tool_read(ctx: RunContext[AgentDeps], input: ReadInput) -> ReadOutput:
    path = Path(input.resource_uri)
    content = path.read_text(encoding=input.encoding)
    output = ReadOutput(content=content, size_bytes=len(content.encode(input.encoding)), resource_uri=str(path))
    ctx.deps.state_manager.log_step(
        Step(
            phase=LoopPhase.EXECUTE,
            action_type=ActionType.READ,
            notes=f"Read {path}",
            outcome=output.model_dump(),
        )
    )
    return output


async def tool_write(ctx: RunContext[AgentDeps], input: WriteInput) -> WriteOutput:
    if _meaningful_word_count(input.rationale) < 5:
        raise NeedsHumanClarification(
            "Write rationale is too vague. Please provide at least five meaningful words explaining why this write is necessary."
        )

    path = Path(input.resource_uri)
    path.parent.mkdir(parents=True, exist_ok=True)

    if input.mode == "create" and path.exists():
        raise NeedsHumanClarification(f"Refusing create mode because {path} already exists. Approve overwrite or choose a new path.")

    if input.mode == "append":
        with path.open("a", encoding="utf-8") as fh:
            fh.write(input.content)
        bytes_written = len(input.content.encode("utf-8"))
    else:
        path.write_text(input.content, encoding="utf-8")
        bytes_written = len(input.content.encode("utf-8"))

    output = WriteOutput(success=True, bytes_written=bytes_written, resource_uri=str(path))
    ctx.deps.state_manager.log_step(
        Step(
            phase=LoopPhase.EXECUTE,
            action_type=ActionType.WRITE,
            notes=input.rationale,
            outcome=output.model_dump(),
        )
    )
    return output


async def tool_query(ctx: RunContext[AgentDeps], input: QueryInput) -> QueryOutput:
    output = QueryOutput(rows=[], row_count=0, columns=[])
    ctx.deps.state_manager.log_step(
        Step(
            phase=LoopPhase.EXECUTE,
            action_type=ActionType.QUERY,
            notes=f"Query requested but no local query backend is configured: {input.sql[:120]}",
            outcome=output.model_dump(),
        )
    )
    return output


async def tool_shell(ctx: RunContext[AgentDeps], input: ShellInput) -> ShellOutput:
    proc = await asyncio.create_subprocess_shell(
        input.command,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    stdout_b, stderr_b = await proc.communicate()
    output = ShellOutput(
        command=input.command,
        stdout=stdout_b.decode(errors="replace"),
        stderr=stderr_b.decode(errors="replace"),
        return_code=proc.returncode,
        success=proc.returncode == 0,
    )
    ctx.deps.state_manager.log_step(
        Step(
            phase=LoopPhase.EXECUTE,
            action_type=ActionType.SHELL,
            notes=input.rationale,
            outcome=output.model_dump(),
            error=output.stderr if output.stderr else None,
        )
    )
    return output
