from app.llm import get_llm


def main():

    llm = get_llm()

    response = llm.invoke(
        "Explain Generative AI in simple language."
    )

    print("\nGemini Response:\n")
    print(response.text)


if __name__ == "__main__":
    main()