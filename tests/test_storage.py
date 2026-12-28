
import json

from engine import storage
from engine.generator import generate_rotation_question
from engine.solver import solve_rotation_question
from engine.option_generator import generate_options


def test_save_and_load_question(tmp_path, monkeypatch):
    # Use a temporary file so the real question bank is untouched.
    test_file = tmp_path / "questions.json"

    monkeypatch.setattr(
        storage,
        "QUESTIONS_FILE",
        test_file
    )

    question = generate_rotation_question(
        start_angle=0,
        step_angle=90,
        sequence_length=3
    )

    answer = solve_rotation_question(question)

    options = generate_options(
        question=question,
        correct_answer=answer,
        seed=42
    )

    storage.save_question(
        question=question,
        options=options,
        correct_answer=answer
    )

    saved_questions = storage.load_questions()

    assert len(saved_questions) == 1
    assert saved_questions[0]["sequence"] == [0, 90, 180]
    assert saved_questions[0]["correct_answer"] == 270
    assert len(saved_questions[0]["options"]) == 4

    # Also verify that the file contains valid JSON.
    with test_file.open("r", encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 1


import pytest


def test_invalid_question_is_not_saved(tmp_path, monkeypatch):
    test_file = tmp_path / "questions.json"

    monkeypatch.setattr(
        storage,
        "QUESTIONS_FILE",
        test_file
    )

    question = generate_rotation_question(
        start_angle=0,
        step_angle=90,
        sequence_length=3
    )

    answer = solve_rotation_question(question)

    options = generate_options(
        question=question,
        correct_answer=answer,
        seed=42
    )

    # Deliberately break the rotation sequence.
    invalid_question = question.copy()
    invalid_question["sequence"] = [0, 90, 270]

    # Saving an invalid question must raise an error.
    with pytest.raises(ValueError, match="Cannot save an invalid question"):
        storage.save_question(
            question=invalid_question,
            options=options,
            correct_answer=answer
        )

    # The invalid question must not be written to the file.
    assert not test_file.exists()
