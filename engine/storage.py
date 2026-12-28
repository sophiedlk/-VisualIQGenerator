
import json
from pathlib import Path
from datetime import datetime, timezone

from engine.validator import validate_question


# Find the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# JSON file used as the question bank.
QUESTIONS_FILE = PROJECT_ROOT / "data" / "questions.json"


def load_questions():
    """Load saved questions; treat an empty file as an empty bank."""

    if not QUESTIONS_FILE.exists():
        return []

    if QUESTIONS_FILE.stat().st_size == 0:
        return []

    try:
        with QUESTIONS_FILE.open("r", encoding="utf-8") as file:
            questions = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            "The question bank contains invalid JSON."
        ) from error

    if not isinstance(questions, list):
        raise ValueError(
            "The question bank must contain a JSON list."
        )

    return questions


def save_question(question, options, correct_answer):
    """Validate and append a question to the JSON question bank."""

    if not isinstance(question, dict):
        raise ValueError("Question must be a dictionary.")

    rule_type = question.get("rule_type")

    errors = validate_question(
        question=question,
        options=options,
        correct_answer=correct_answer,
    )

    if errors:
        raise ValueError(
            "Cannot save an invalid question: "
            + "; ".join(errors)
        )

    record = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "family": question["family"],
        "rule_type": rule_type,
        "difficulty": question["difficulty"],
        "parameters": question["parameters"],
        "options": options,
        "correct_answer": correct_answer,
        "prompt": question["prompt"],
        "explanation": question["explanation"],
    }

    if rule_type == "matrix":
        record["matrix"] = question["matrix"]

    else:
        record["sequence"] = question["sequence"]

        if rule_type != "geometry":
            record["missing_step"] = question["missing_step"]

    # Ensure the data directory exists.
    QUESTIONS_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    questions = load_questions()
    questions.append(record)

    # Write to a temporary file before replacing the question bank.
    temporary_file = QUESTIONS_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(
            questions,
            file,
            ensure_ascii=False,
            indent=2,
        )

    temporary_file.replace(QUESTIONS_FILE)

    return record
