from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterator

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from Atyclaw.core.state import RuntimeState
from Atyclaw.providers.openai_provider import create_model
from Atyclaw.tools.registry import build_tools

ACTOR_PROMPT = """You are the actor node in AtyClaw's ReAct workflow.

You implement the user's task using tools. Work inside the workspace only.

Rules:
- Use FileWriteTool for new files.
- Use FileReadTool before editing existing files.
- Use FileEditTool for focused edits.
- Use BashTool to run commands and test results.
- BashTool already runs inside the workspace. Use relative paths, never "cd /workspace".
- End with a concise summary of files changed and commands run.
"""


def stream_agent_events(task: str, *, workspace: str | Path, max_loops: int = 10) -> Iterator[dict[str, Any]]:
    state = RuntimeState(Path(workspace))
    tools = build_tools(state)
    tool_map = {tool.name: tool for tool in tools}
    agent = create_model().bind_tools(tools)
    messages = [SystemMessage(content=ACTOR_PROMPT), HumanMessage(content=task)]
    last_content: Any = ""

    for _ in range(max_loops):
        response = agent.invoke(messages)
        print("\n========== DEBUG ==========")

        print("模型普通回复：")
        print(repr(response.content))

        print("\n标准工具调用：")
        print(response.tool_calls)

        print("\n原始附加信息：")
        print(response.additional_kwargs)

        print("\n响应元数据：")
        print(response.response_metadata)

        print("===========================\n")
        messages.append(response)
        last_content = response.content
        yield {"type": "ai_message", "content": last_content}
        calls = getattr(response, "tool_calls", None) or []
        if not calls:
            break
        for call in calls:
            name, args, call_id = call["name"], call.get("args", {}), call.get("id", "")
            yield {"type": "tool_call", "name": name, "args": args}
            try:
                if name not in tool_map:
                    raise ValueError(f"Unknown tool: {name}")
                result = tool_map[name].invoke(args)
            except Exception as exc:
                result = {"error": str(exc)}
            tool_message = ToolMessage(content=json.dumps(result, ensure_ascii=False, default=str), tool_call_id=call_id, name=name)
            messages.append(tool_message)
            yield {"type": "tool_result", "name": name, "result": result}

    yield {"type": "final_answer", "content": last_content}
