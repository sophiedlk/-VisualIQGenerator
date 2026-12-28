import pytest

from engine.matrix_generator import generate_matrix_question
from engine.matrix_solver import solve_matrix_question


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_solver_matches_generator_answer(difficulty):
    question = generate_matrix_question(
        difficulty=difficulty,
        seed=42,
    )

    answer = solve_matrix_question(question)

    assert answer == question["correct_answer"]


def test_solver_does_not_depend_on_stored_answer():
    question = generate_matrix_question(seed=42)
    question["correct_answer"] = "wrong_answer"

    answer = solve_matrix_question(question)

    assert answer != "wrong_answer"


def test_solver_rejects_invalid_matrix_dimensions():
    question = generate_matrix_question(seed=42)
    question["matrix"] = [["triangle", "circle"]]

    with pytest.raises(ValueError):
        solve_matrix_question(question)


def test_solver_rejects_non_empty_missing_cell():
    question = generate_matrix_question(seed=42)
    question["matrix"][1][1] = "star"

    with pytest.raises(ValueError):
        solve_matrix_question(question)


def test_solver_rejects_unknown_shape():
    question = generate_matrix_question(seed=42)
    question["matrix"][0][0] = "unknown"

    with pytest.raises(ValueError):
        solve_matrix_question(question)


def test_solver_rejects_invalid_first_row():
    question = generate_matrix_question(seed=42)
    question["matrix"][0][1] = "star"

    with pytest.raises(ValueError):
        solve_matrix_question(question)


def test_solver_rejects_invalid_second_row():
    question = generate_matrix_question(seed=42)
    question["matrix"][1][0] = "hexagon"

    with pytest.raises(ValueError):
        solve_matrix_question(question)


def test_solver_rejects_non_matrix_question():
    question = generate_matrix_question(seed=42)
    question["rule_type"] = "rotation"

    with pytest.raises(ValueError):
        solve_matrix_question(question)
