
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()


def get_llm():

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing in .env")

    if not model:
        raise ValueError("GEMINI_MODEL is missing in .env")

    llm = ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key
    )

    return llm
