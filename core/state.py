from dataclasses import dataclass
from pathlib import Path


@dataclass
class RuntimeState:
    workspace: Path

    def __post_init__(self) -> None:
        self.workspace = self.workspace.expanduser().resolve()
        self.workspace.mkdir(parents=True, exist_ok=True)

    def resolve(self, file_path: str | Path) -> Path:
        candidate = Path(file_path).expanduser()
        if not candidate.is_absolute():
            candidate = self.workspace / candidate
        resolved = candidate.resolve()
        if resolved != self.workspace and self.workspace not in resolved.parents:
            raise ValueError(f"path must stay inside workspace: {self.workspace}")
        return resolved
