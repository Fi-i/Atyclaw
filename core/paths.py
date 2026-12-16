from pathlib import Path
from .state import RuntimeState


def resolve_workspace_path(state: RuntimeState, path: str | Path) -> Path:
    return state.resolve(path)
