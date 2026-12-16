from pathlib import Path
from Atyclaw.core.state import RuntimeState


def read_file(state: RuntimeState, file_path: str, offset: int = 0, limit: int = 2000) -> str:
    if offset < 0 or limit < 0:
        raise ValueError("offset and limit must be non-negative")
    path = state.resolve(file_path)
    return "\n".join(path.read_text(encoding="utf-8").splitlines()[offset:offset + limit])


def write_file(state: RuntimeState, file_path: str, content: str) -> str:
    path = state.resolve(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return f"Wrote {len(content)} characters to {path}"


def edit_file(state: RuntimeState, file_path: str, old_text: str, new_text: str) -> str:
    path = state.resolve(file_path)
    content = path.read_text(encoding="utf-8")
    count = content.count(old_text)
    if count != 1:
        raise ValueError(f"old_text must match exactly once; found {count}")
    path.write_text(content.replace(old_text, new_text, 1), encoding="utf-8")
    return f"Edited {path}"
