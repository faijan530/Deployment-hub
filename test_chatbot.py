from app.chatbot import generate_response


def main():

    question = "Explain Artificial Intelligence in simple language."

    answer = generate_response(question)

    print("\nGemini Chatbot Response:\n")
    print(answer)


if __name__ == "__main__":
    main()