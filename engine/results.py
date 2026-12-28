
import json
from pathlib import Path
from datetime import datetime, timezone


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_FILE = PROJECT_ROOT / "data" / "results.json"


def load_results():
    """Load all saved student answer records."""

    if not RESULTS_FILE.exists() or RESULTS_FILE.stat().st_size == 0:
        return []

    try:
        with RESULTS_FILE.open("r", encoding="utf-8") as file:
            results = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(
            "The results file contains invalid JSON."
        ) from error

    if not isinstance(results, list):
        raise ValueError("The results file must contain a JSON list.")

    return results


def record_answer(
    student_name,
    question,
    selected_answer,
    correct_answer
):
    """Validate and save one student's answer."""

    student_name = student_name.strip()

    if not student_name:
        raise ValueError("Student name cannot be empty.")

    if len(student_name) > 60:
        raise ValueError("Student name cannot exceed 60 characters.")

    rule_type = question.get("rule_type")

    if rule_type == "matrix":
        if not isinstance(selected_answer, str) or not isinstance(
            correct_answer, str
        ):
            raise ValueError("Matrix answers must be shape names.")

    elif rule_type == "geometry":
        if not isinstance(selected_answer, dict) or not isinstance(
            correct_answer, dict
        ):
            raise ValueError("Geometry answers must be line-state dictionaries.")

        required_keys = {"diagonal", "vertical", "horizontal"}

        for answer in (selected_answer, correct_answer):
            if not required_keys.issubset(answer.keys()):
                raise ValueError("Geometry answer has an invalid structure.")

            if answer["diagonal"] not in {
                "none", "descending", "ascending", "both"
            }:
                raise ValueError("Geometry answer has an invalid diagonal state.")

            if type(answer["vertical"]) is not bool or type(
                answer["horizontal"]
            ) is not bool:
                raise ValueError("Geometry line states must be Boolean values.")

    else:
        if (
            type(selected_answer) is not int
            or not 0 <= selected_answer < 360
        ):
            raise ValueError(
                "Selected answer must be an angle from 0 to 359."
            )

        if (
            type(correct_answer) is not int
            or not 0 <= correct_answer < 360
        ):
            raise ValueError(
                "Correct answer must be an angle from 0 to 359."
            )

    record = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "student_name": student_name,
        "difficulty": question["difficulty"],
        "family": question["family"],
        "rule_type": rule_type,
        "sequence": question.get("sequence", []),
        "selected_answer": selected_answer,
        "correct_answer": correct_answer,
        "is_correct": selected_answer == correct_answer,
    }

    if rule_type == "matrix":
        record["matrix"] = question["matrix"]

    if rule_type == "geometry":
        record["prompt"] = question.get("prompt", "")
        record["explanation"] = question.get("explanation", "")

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    results = load_results()
    results.append(record)

    temporary_file = RESULTS_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=2)

    temporary_file.replace(RESULTS_FILE)

    return record


def get_student_stats(student_name):
    """Calculate statistics for one student."""

    student_results = [
        result
        for result in load_results()
        if result.get("student_name") == student_name
    ]

    total = len(student_results)
    correct = sum(
        1 for result in student_results
        if result.get("is_correct") is True
    )
    incorrect = total - correct

    percentage = round(correct / total * 100, 2) if total else 0.0

    return {
        "student_name": student_name,
        "total_answered": total,
        "correct": correct,
        "incorrect": incorrect,
        "percentage": percentage,
    }


def get_leaderboard(min_answers=10):
    """Rank students by percentage of correct answers."""

    if type(min_answers) is not int or min_answers < 1:
        raise ValueError("Minimum answers must be a positive integer.")

    student_totals = {}

    for result in load_results():
        name = result.get("student_name")

        if not isinstance(name, str) or not name.strip():
            continue

        if name not in student_totals:
            student_totals[name] = {
                "student_name": name,
                "total_answered": 0,
                "correct": 0,
            }

        student_totals[name]["total_answered"] += 1

        if result.get("is_correct") is True:
            student_totals[name]["correct"] += 1

    leaderboard = []

    for student in student_totals.values():
        total = student["total_answered"]

        if total < min_answers:
            continue

        correct = student["correct"]

        leaderboard.append({
            "student_name": student["student_name"],
            "total_answered": total,
            "correct": correct,
            "incorrect": total - correct,
            "percentage": round(correct / total * 100, 2),
        })

    leaderboard.sort(
        key=lambda student: (
            -student["percentage"],
            student["student_name"].casefold(),
        )
    )

    previous_percentage = None
    current_rank = 0

    for position, student in enumerate(leaderboard, start=1):
        if student["percentage"] != previous_percentage:
            current_rank = position
            previous_percentage = student["percentage"]

        student["rank"] = current_rank

    return leaderboard
