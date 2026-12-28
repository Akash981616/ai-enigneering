def main() -> None:
    from .agent import run_agent

    print("Groq agent ready. Type 'exit' to quit.")
    while True:
        try:
            prompt = input("You: ").strip()
        except EOFError:
            print()
            break

        if prompt.lower() in {"exit", "quit"}:
            break
        if prompt:
            print(f"Agent: {run_agent(prompt)}")
