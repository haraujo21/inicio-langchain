from __future__ import annotations

from agent import DEFAULT_QUESTION, check_ollama_status, run_agent, setup_instructions


def run_agent_test() -> bool:
    status = check_ollama_status()

    print("Smoke test for local LangChain + Ollama setup")
    print("=" * 50)
    print(f"Base URL: {status['base_url']}")
    print(f"Requested model: {status['model']}")

    if not status["server_reachable"]:
        print("Ollama server is not reachable yet.")
        print()
        print(setup_instructions())
        return False

    if not status["model_available"]:
        available_models = ", ".join(status["available_models"]) or "none"
        print("Requested model is not installed yet.")
        print(f"Available models: {available_models}")
        print()
        print(setup_instructions())
        return False

    answer = run_agent(DEFAULT_QUESTION)
    print("Smoke test passed.")
    print("Answer:")
    print(answer)
    return True


if __name__ == "__main__":
    raise SystemExit(0 if run_agent_test() else 1)
