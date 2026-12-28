import pytest

from engine.matrix_generator import generate_matrix_question
from engine.matrix_option_generator import generate_matrix_options


def test_matrix_options_are_four_unique_values():
    question = generate_matrix_question(seed=42)

    answer = question["correct_answer"]
    options = generate_matrix_options(answer, seed=42)

    assert len(options) == 4
    assert len(set(options)) == 4
    assert options.count(answer) == 1


def test_matrix_options_are_reproducible_with_seed():
    question = generate_matrix_question(seed=42)
    answer = question["correct_answer"]

    first = generate_matrix_options(answer, seed=42)
    second = generate_matrix_options(answer, seed=42)

    assert first == second


def test_matrix_options_reject_invalid_answer():
    with pytest.raises(ValueError):
        generate_matrix_options("unknown", seed=42)
