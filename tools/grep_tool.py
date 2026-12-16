import fnmatch
import re
from Atyclaw.core.state import RuntimeState


def grep(state: RuntimeState, pattern: str, path: str = ".", glob: str | None = None,
         head_limit: int = 50, ignore_case: bool = False) -> str:
    root = state.resolve(path)
    files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
    regex = re.compile(pattern, re.IGNORECASE if ignore_case else 0)
    matches: list[str] = []
    for file in files:
        state.resolve(file)
        if glob and not fnmatch.fnmatch(file.name, glob):
            continue
        try:
            for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
                if regex.search(line):
                    matches.append(f"{file.relative_to(state.workspace)}:{number}:{line}")
                    if len(matches) >= head_limit:
                        return "\n".join(matches)
        except UnicodeDecodeError:
            continue
    return "\n".join(matches) or "No matches found."
