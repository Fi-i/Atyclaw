import subprocess
from Atyclaw.core.state import RuntimeState


def run_bash(state: RuntimeState, command: str, timeout_seconds: int = 30) -> str:
    try:
        result = subprocess.run(command, cwd=state.workspace, shell=True, text=True,
                                capture_output=True, timeout=timeout_seconds)
        output = (result.stdout + result.stderr).strip()
        return f"exit_code={result.returncode}\n{output}"
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError(f"command timed out after {timeout_seconds} seconds") from exc
