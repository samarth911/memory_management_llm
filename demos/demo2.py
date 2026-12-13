from demos.common import read_input, request_answer, should_return

SYSTEM_MESSAGE = "You are a helpful assistant. Use the conversation messages provided to answer."


def build_messages(history, question):
    messages = [{"role": "system", "content": SYSTEM_MESSAGE}]
    messages.extend(history)
    messages.append({"role": "user", "content": question})
    return messages


def run(model):
    history = []
    print("Chat-context demo. Earlier turns are resent with each message.")
    print("Enter /clear to clear this chat, or /back to return to the menu.\n")

    while True:
        question = read_input()
        if question is None or should_return(question):
            return
        if question.lower() == "/clear":
            history.clear()
            print("Chat history cleared.\n")
            continue
        if not question:
            continue

        answer = request_answer(build_messages(history, question), model)
        if answer is not None:
            history.extend(
                [
                    {"role": "user", "content": question},
                    {"role": "assistant", "content": answer},
                ]
            )
            print(f"Assistant > {answer}\n")