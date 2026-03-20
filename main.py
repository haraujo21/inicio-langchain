from __future__ import annotations

import sys

from agent import DEFAULT_BASE_URL, DEFAULT_MODEL, DEFAULT_QUESTION, run_agent


def main() -> int:
    question = " ".join(sys.argv[1:]).strip() or DEFAULT_QUESTION

    print("Starting LangChain with local Ollama and Llama...")
    print(f"Base URL: {DEFAULT_BASE_URL}")
    print(f"Model: {DEFAULT_MODEL}")
    print(f"Question: {question}")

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
