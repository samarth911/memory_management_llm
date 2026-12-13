from llm import chat_with_ollama


def read_input(prompt="You > "):
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None


def request_answer(messages, model):
    try:
        return chat_with_ollama(messages, model=model)
    except Exception as exc:
        print(f"\nOllama request failed: {exc}")
        print("Check that Ollama is running and the selected model is installed.\n")
        return None


def should_return(message):
    return message.lower() in {"/back", "/exit", "/quit"}