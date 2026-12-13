import json

from demos.common import read_input, request_answer, should_return
from memory import (
    MEMORY_PATH,
    clear_memory,
    extract_memories,
    load_memory,
    merge_memories,
    save_memory,
)

SYSTEM_PROMPT = (
    "You are a helpful assistant. Use the saved user memory below when relevant. "
    "Do not claim to remember facts that are not present. If the memory is empty, say so.\n\n"
    "SAVED USER MEMORY:\n{}"
)


def build_messages(memory, history, question):
    memory_text = json.dumps(memory, ensure_ascii=False, indent=2)
    messages = [{"role": "system", "content": SYSTEM_PROMPT.format(memory_text)}]
    messages.extend(history)
    messages.append({"role": "user", "content": question})
    return messages


def run(model):
    history = []
    print(f"Persistent-memory demo. Facts are stored in {MEMORY_PATH.name}.")
    print("Enter /memory to inspect facts, /forget to delete them, /clear to clear chat,")
    print("or /back to return to the menu.\n")

    while True:
        question = read_input()
        if question is None or should_return(question):
            return
        if question.lower() == "/clear":
            history.clear()
            print("Chat history cleared. Saved memory was not changed.\n")
            continue
        if question.lower() == "/memory":
            print(f"Memory file: {MEMORY_PATH}")
            print(json.dumps(load_memory(), ensure_ascii=False, indent=2))
            print()
            continue
        if question.lower() == "/forget":
            confirmation = read_input("Delete all saved memory? Type yes to confirm: ")
            if confirmation and confirmation.lower() == "yes":
                clear_memory()
                print("Saved memory deleted.\n")
            else:
                print("Memory was not changed.\n")
            continue
        if not question:
            continue

        messages = build_messages(load_memory(), history, question)
        answer = request_answer(messages, model)
        if answer is None:
            continue

        history.extend(
            [
                {"role": "user", "content": question},
                {"role": "assistant", "content": answer},
            ]
        )
        print(f"Assistant > {answer}\n")

        extracted = extract_memories(question)
        if extracted:
            updated = merge_memories(load_memory(), extracted)
            save_memory(updated)
            print(f"Saved memory fields: {', '.join(extracted)}\n")
        else:
            print("No supported memory facts detected in that message.\n")