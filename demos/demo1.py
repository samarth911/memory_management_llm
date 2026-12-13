from demos.common import read_input, request_answer, should_return

SYSTEM_MESSAGE = (
    "You are a helpful assistant. You have no access to earlier conversations. "
    "If the current message does not provide a personal fact, do not guess it."
)


def build_messages(question):
    return [
        {"role": "system", "content": SYSTEM_MESSAGE},
        {"role": "user", "content": question},
    ]


def run(model):
    print("Stateless chat. Each message is sent without earlier turns.")
    print("Enter /back to return to the menu.\n")

    while True:
        question = read_input()
        if question is None or should_return(question):
            return
        if not question:
            continue

        answer = request_answer(build_messages(question), model)
        if answer is not None:
            print(f"Assistant > {answer}\n")