#!/usr/bin/env python3

from __future__ import annotations

import sys

from agent import (
    DEFAULT_QUESTION,
    check_ollama_status,
    run_agent,
    setup_instructions,
)


def main() -> int:
    question = " ".join(sys.argv[1:]).strip() or DEFAULT_QUESTION
    status = check_ollama_status()

    print("Local Ollama preflight")
    print(f"Base URL: {status['base_url']}")
    print(f"Requested model: {status['model']}")

    if not status["server_reachable"]:
        print("Status: Ollama server is not reachable.")
        print()
        print(setup_instructions())
        return 1

    print("Status: Ollama server is running.")

    if not status["model_available"]:
        available_models = ", ".join(status["available_models"]) or "none"
        print("Status: requested model is not installed yet.")
        print(f"Available models: {available_models}")
        print()
        print(setup_instructions())
        return 1

    print("Status: requested model is available.")
    print()
    print(f"Running question: {question}")

    try:
        answer = run_agent(question)
    except RuntimeError as exc:
        print()
        print(exc)
        return 1

    print()
    print("Answer:")
    print(answer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
