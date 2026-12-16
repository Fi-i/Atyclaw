from typing import Annotated

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from Atyclaw.core.state import RuntimeState


class TodoItem(TypedDict):
    """A single planned unit of work."""

    id: str
    content: str
    status: str
    note: str


class VerificationResult(TypedDict):
    """Output from running one verification command."""

    command: str
    ok: bool
    exit_code: int | None
    stdout: str
    stderr: str


class VerificationCheck(TypedDict):
    """Outcome of one acceptance check."""

    name: str
    passed: bool
    detail: str


class AtyclawGraphState(TypedDict, total=False):
    """Shared state for the Plan-Execute-Verify graph."""

    task: str
    runtime: RuntimeState
    messages: Annotated[list[BaseMessage], add_messages]
    plan_summary: str
    todos: list[TodoItem]
    acceptance_criteria: list[str]
    verification_commands: list[str]
    verification_results: list[VerificationResult]
    verification_checks: list[VerificationCheck]
    passed: bool
    attempts: int
    max_attempts: int
    last_error: str
    last_actor_summary: str
    final_answer: str
