import csv

from datetime import datetime, timezone
from pathlib import Path


FEEDBACK_FILE = Path(__file__).resolve().parent.parent / "feedback.csv"


def save_feedback(response_id, question, response, rating, feedback=""):

    if rating not in ["positive", "negative"]:
        raise ValueError("Invalid feedback rating.")

    file_exists = FEEDBACK_FILE.exists() and FEEDBACK_FILE.stat().st_size > 0

    with FEEDBACK_FILE.open(
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "response_id",
                "timestamp",
                "question",
                "response",
                "rating",
                "feedback"
            ])

        writer.writerow([
            response_id,
            datetime.now(timezone.utc).isoformat(),
            question,
            response,
            rating,
            feedback
        ])