if __name__ == "__main__":
    print("MyBIAnalyzer - Ask questions about your data")
    print("Type 'quit' to exit\n")

    while True:
        question = input("You: ").strip()
        if question.lower() in ('quit', 'exit', 'q'):
            break
        if question:
            ask(question)
