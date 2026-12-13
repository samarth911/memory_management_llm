# MEMORA – Understanding AI Memory

A small command-line + Ollama application for demonstrating:

1. **Demo 1 – Stateless:** only the current question is sent to the LLM.
2. **Demo 2 – Short-term context:** prior messages in the active CLI session are resent with the current question.
3. **Demo 3 – Persistent memory:** selected facts are extracted into `memory.json`, loaded on later interactions, and included in the LLM system prompt.

## Requirements

- macOS, Windows, or Linux
- Python 3.9+
- Ollama installed and running
- A model downloaded locally (default: `llama3.2:3b`)

## macOS setup

Open Terminal and navigate to the project folder.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install Ollama from https://ollama.com/download/mac, then run:

```bash
ollama pull llama3.2:3b
ollama serve
```

If Ollama is already running as a macOS app, you usually do not need to run `ollama serve` separately.

In a second Terminal window, run the app from the project directory:

```bash
cd memora
source .venv/bin/activate
python cli.py
```

Choose a demo from the terminal menu. Set `OLLAMA_MODEL` before launch to use another installed model.

## Live demo script

### Demo 1 – No Memory

1. Choose Demo 1 from the terminal menu.
2. Enter: `My name is Tarun`.
3. Enter: `What is my name?`.
4. Each request contains only the system message and current user message; the earlier turn is absent.

Demo 1 deliberately does not retain or send chat history.

### Demo 2 – Chat Context

1. Choose Demo 2 from the terminal menu.
2. Enter: `My name is Tarun`.
3. Enter: `I am learning Python`.
4. Ask: `What is my name and what am I learning?`.
5. Earlier user and assistant messages are included in each request.
6. Exit and restart the CLI to clear its in-memory chat history.

### Demo 3 – Persistent Memory

1. Choose Demo 3 from the terminal menu.
2. Enter: `My name is Tarun`.
3. Enter: `I am a Python developer`.
4. Enter `/memory` to display the actual `memory.json` contents.
5. Exit and restart the CLI with `python cli.py`.
6. Choose Demo 3 and ask: `Do you remember me?`.
7. Saved facts are included in the system prompt for the model.

## Architecture

```text
CLI menu
    |
    +-- Demo 1: current question only
    |
    +-- Demo 2: session history + current question
    |
    +-- Demo 3: memory.json -> retrieved facts -> system prompt
    |
    v
Ollama local chat API
    |
    v
Llama 3.2 3B response
```

## Important limitations

- The fact extractor is intentionally rule-based. It recognizes common statements about name, age, location, profession, education, learning, interests, preferences, languages, skills, goals, and other `My ... is ...` details. State facts explicitly, for example: `I live in Mumbai`, `I enjoy cricket`, or `My favorite color is green`.
- It is not a general-purpose natural-language memory extraction engine; unrecognized phrasing may not be saved. Repeated interests, learning topics, languages, skills, and goals are accumulated.
- Demo 2 history lives in memory while the CLI is running and is not written to disk.
- Demo 3 persists facts in a local JSON file. This is not encrypted and should only be used with non-sensitive workshop examples.
- The model's context window is finite. Sending more history consumes more tokens; real applications use summarization and retrieval to manage long conversations.
- The LLM does not update its weights or learn the user's identity. The application retrieves stored facts and supplies them in the prompt.

## Troubleshooting

**Connection refused / cannot connect to Ollama**
- Open the Ollama app, or run `ollama serve`.
- Check `http://localhost:11434` in a browser or run `ollama list`.

**Model not found**
```bash
ollama pull llama3.2:3b
ollama list
```

**Slow responses**
- The first model run may take longer while it loads.
- Close memory-heavy applications or use a smaller model if your laptop struggles.

**Memory not retained**
- Confirm that `memory.json` is in the same project folder as `memory.py`.
- In Demo 3, enter `/memory` to inspect the saved file contents.
