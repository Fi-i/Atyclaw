import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def create_model() -> ChatOpenAI:
    """Create a LangChain chat model using Zhipu's OpenAI-compatible API."""

    # 明确读取 Atyclaw 项目根目录下的 .env
    env_path = Path(__file__).resolve().parents[1] / ".env"
    load_dotenv(dotenv_path=env_path)

    api_key = os.getenv("API_KEY")
    model = os.getenv("MODEL")
    base_url = os.getenv(
        "BASE_URL",
    )

    if not api_key:
        raise RuntimeError(
            f"ZHIPU_API_KEY is missing; set it in {env_path}"
        )

    return ChatOpenAI(
        api_key=api_key,
        base_url=base_url,
        model=model,
        temperature=0,
    )