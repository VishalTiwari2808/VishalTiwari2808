"""A tiny rule-based command-line assistant for Python practice."""

from datetime import datetime


def respond(message: str) -> str:
    """Return a response for a supported command."""
    command = message.strip().lower()

    if command in {"hello", "hi", "hey"}:
        return "Hello! I'm your Python practice assistant."
    if command in {"time", "what time is it"}:
        return f"The current time is {datetime.now().astimezone().strftime('%H:%M:%S')}."
    if command in {"date", "what is the date"}:
        return f"Today's date is {datetime.now().astimezone().strftime('%Y-%m-%d')}."
    if command == "help":
        return "Try: hello, time, date, about, help, or exit."
    if command == "about":
        return "I'm a small rule-based assistant written in Python."
    return "I don't know that command yet. Type 'help' to see what I can do."


def main() -> None:
    print("Python Assistant — type 'help' for commands.")
    while True:
        try:
            message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nAssistant: Goodbye!")
            break

        if message.strip().lower() in {"exit", "quit"}:
            print("Assistant: Goodbye!")
            break

        print(f"Assistant: {respond(message)}")


if __name__ == "__main__":
    main()
