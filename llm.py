import requests

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"


def chat_with_ollama(messages, model="llama3.2:3b", timeout=120):
    """Send the exact messages list to Ollama and return its response text."""
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
    }
    response = requests.post(OLLAMA_CHAT_URL, json=payload, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    return data["message"]["content"].strip()
