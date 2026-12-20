
from app.security import validate_output


test_responses = [
    "Python is a programming language.",
    "",
    None,
    "A" * 10001
]


for response in test_responses:

    valid, result = validate_output(response)

    print("\nResponse:", str(response)[:50])
    print("Valid:", valid)
    print("Result:", result)
