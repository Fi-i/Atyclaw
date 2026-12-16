from langchain_core.tools import StructuredTool
from Atyclaw.core.state import RuntimeState
from Atyclaw.tools.bash_tool import run_bash
from Atyclaw.tools.file_tools import edit_file, read_file, write_file
from Atyclaw.tools.grep_tool import grep


def build_tools(state: RuntimeState) -> list[StructuredTool]:
    return [
        StructuredTool.from_function(name="FileReadTool", func=lambda file_path, offset=0, limit=2000: read_file(state, file_path, offset, limit), description="Read a workspace file with line offset and limit."),
        StructuredTool.from_function(name="FileWriteTool", func=lambda file_path, content: write_file(state, file_path, content), description="Create or overwrite a workspace file."),
        StructuredTool.from_function(name="FileEditTool", func=lambda file_path, old_text, new_text: edit_file(state, file_path, old_text, new_text), description="Replace a unique text fragment in a workspace file."),
        StructuredTool.from_function(name="GrepTool", func=lambda pattern, path=".", glob=None, head_limit=50, ignore_case=False: grep(state, pattern, path, glob, head_limit, ignore_case), description="Search workspace files using a regular expression."),
        StructuredTool.from_function(name="BashTool", func=lambda command, timeout_seconds=30: run_bash(state, command, timeout_seconds), description="Run a command with workspace as current directory and a timeout."),
    ]
