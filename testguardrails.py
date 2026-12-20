
from app.guardrails import validate_user_data


test_cases = [
    (25, "faijan@example.com", "friendly"),
    (12, "faijan@example.com", "friendly"),
    (25, "invalid-email", "professional"),
    (25, "faijan@example.com", "angry")
]


for age, email, tone in test_cases:

    valid, result = validate_user_data(age, email, tone)

    print("\nAge:", age)
    print("Email:", email)
    print("Tone:", tone)
    print("Valid:", valid)
    print("Result:", result)
