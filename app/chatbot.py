
import logging

from app.llm import get_llm
from app.security import validate_input, detect_prompt_injection, validate_output


logging.basicConfig(
    filename="security.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def generate_response(prompt):

    valid, message = validate_input(prompt)

    if not valid:
        logging.warning("Invalid input rejected")
        return message

    if detect_prompt_injection(prompt):
        logging.warning("Possible prompt injection detected")
        return "Your message contains suspicious instructions and cannot be processed."

    try:
        llm = get_llm()
        response = llm.invoke(prompt)

        answer = response.text

        output_valid, validated_answer = validate_output(answer)

        if not output_valid:
            logging.warning("Invalid AI output rejected")
            return validated_answer

        logging.info("Chatbot request completed successfully")

        return validated_answer

    except Exception:
        logging.exception("Chatbot request failed")
        return "Something went wrong while generating the response."
