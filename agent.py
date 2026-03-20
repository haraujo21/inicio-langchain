from __future__ import annotations

import json
import os
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

DEFAULT_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
DEFAULT_QUESTION = "what is the weather in Sao Paulo?"


@tool
def get_weather(city: str) -> str:
    """Return a mock weather report for a city."""
    normalized_city = city.strip() or "the requested city"
    return f"The forecast for {normalized_city} is sunny with light winds."


def _model_matches(requested_model: str, available_model: str) -> bool:
    requested_base = requested_model.split(":", 1)[0]
    available_base = available_model.split(":", 1)[0]
    return requested_model == available_model or requested_base == available_base


def check_ollama_status(
    model: str | None = None,
    base_url: str | None = None,
) -> dict[str, Any]:
    selected_model = model or DEFAULT_MODEL
    selected_base_url = (base_url or DEFAULT_BASE_URL).rstrip("/")
    status: dict[str, Any] = {
        "base_url": selected_base_url,
        "model": selected_model,
        "server_reachable": False,
        "model_available": False,
        "available_models": [],
    }

    try:
        with urlopen(f"{selected_base_url}/api/tags", timeout=5) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, OSError, TimeoutError, json.JSONDecodeError):
        return status

    available_models = [
        item.get("name", "")
        for item in payload.get("models", [])
        if item.get("name")
    ]

    status["server_reachable"] = True
    status["available_models"] = available_models
    status["model_available"] = any(
        _model_matches(selected_model, available_model)
        for available_model in available_models
    )
    return status


def setup_instructions(
    model: str | None = None,
    base_url: str | None = None,
) -> str:
    selected_model = model or DEFAULT_MODEL
    selected_base_url = base_url or DEFAULT_BASE_URL
    lines = [
        "Local Ollama setup is still missing.",
        f"Expected base URL: {selected_base_url}",
        f"Requested model: {selected_model}",
        "",
        "Next steps:",
        "1. Install Ollama from https://ollama.com/download",
        "2. Start the Ollama app or run `ollama serve`",
        f"3. Pull the model with `ollama pull {selected_model}`",
        "4. Run the agent again with `uv run python main.py`",
        "",
        "Tip: use `OLLAMA_MODEL=llama3.1:8b` if you want a stronger Llama model.",
    ]
    return "\n".join(lines)


def build_agent(
    model: str | None = None,
    base_url: str | None = None,
    temperature: float = 0.1,
    debug: bool = False,
):
    selected_model = model or DEFAULT_MODEL
    selected_base_url = base_url or DEFAULT_BASE_URL
    chat_model = init_chat_model(
        selected_model,
        model_provider="ollama",
        base_url=selected_base_url,
        temperature=temperature,
    )
    return create_agent(
        model=chat_model,
        tools=[get_weather],
        system_prompt=(
            "You are a helpful assistant running locally through Ollama with a "
            "Llama model. Use the weather tool when the user asks about weather "
            "or forecast information. For everything else, answer directly and "
            "keep the response concise."
        ),
        debug=debug,
        name="local_llama_agent",
    )


def extract_final_text(result: dict[str, Any]) -> str:
    messages = result.get("messages", [])
    if not messages:
        return str(result)

    content = getattr(messages[-1], "content", messages[-1])
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts: list[str] = []
        for block in content:
            if isinstance(block, str):
                text_parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                text = block.get("text", "")
                if text:
                    text_parts.append(text)
        if text_parts:
            return "\n".join(text_parts)

    return str(content)


def run_agent(
    question: str = DEFAULT_QUESTION,
    model: str | None = None,
    base_url: str | None = None,
    debug: bool = False,
) -> str:
    status = check_ollama_status(model=model, base_url=base_url)

    if not status["server_reachable"]:
        raise RuntimeError(setup_instructions(model=model, base_url=base_url))

    if not status["model_available"]:
        available_models = ", ".join(status["available_models"]) or "none"
        raise RuntimeError(
            f"Model '{status['model']}' is not available in Ollama.\n"
            f"Available models: {available_models}\n\n"
            f"{setup_instructions(model=model, base_url=base_url)}"
        )

    agent = build_agent(model=model, base_url=base_url, debug=debug)
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]}
    )
    return extract_final_text(result)


if __name__ == "__main__":
    print(run_agent())
