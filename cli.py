import os

from demos import demo1, demo2, demo3

DEFAULT_MODEL = "llama3.2:3b"
MODEL_NAME = os.environ.get("OLLAMA_MODEL", DEFAULT_MODEL)

# Comment out a registration to hide that demo from the menu on the next launch.
DEMO_REGISTRY = [
    ("1", "Demo 1 · No Memory", demo1.run),
    ("2", "Demo 2 · Chat Context", demo2.run),
    ("3", "Demo 3 · Persistent Memory", demo3.run),
]


def main():
    print("MEMORA · Ollama CLI")
    print(f"Model: {MODEL_NAME}")
    print("Type q at the menu to quit.\n")

    while True:
        print("Choose a demo:")
        for key, title, _ in DEMO_REGISTRY:
            print(f"  {key}. {title}")
        choice = input("Selection: ").strip().lower()

        if choice in {"q", "quit", "exit"}:
            print("Goodbye.")
            return

        selected_demo = next(
            (entry for entry in DEMO_REGISTRY if entry[0] == choice),
            None,
        )
        if selected_demo is None:
            print("That demo is not enabled. Choose a listed number or q.\n")
            continue

        _, title, run_demo = selected_demo
        print(f"\n{title} · model {MODEL_NAME}")
        run_demo(MODEL_NAME)
        print()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")