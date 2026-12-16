from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.panel import Panel
from rich.pretty import Pretty

from Atyclaw.core.agent import stream_agent_events

app = typer.Typer(help="AtyClaw workspace task agent")
console = Console()


@app.callback(invoke_without_command=True)
def main(
    task: Annotated[str, typer.Argument(help="Task for the agent")],
    workspace: Annotated[Path, typer.Option(help="Workspace directory")] = Path.cwd() / "atyclaw-workspace",
) -> None:
    """Run a task in an automatically created workspace."""
    for event in stream_agent_events(task, workspace=workspace):
        kind = event["type"]
        if kind == "tool_call":
            console.print(Panel(Pretty(event["args"]), title=f"Tool call · {event['name']}", border_style="cyan"))
        elif kind == "tool_result":
            console.print(Panel(Pretty(event["result"]), title=f"Tool result · {event['name']}", border_style="green"))
        elif kind == "final_answer":
            console.print(Panel(str(event["content"]), title="Final answer", border_style="magenta"))


if __name__ == "__main__":
    app()
