import pytest

from engine.matrix_generator import (
    generate_matrix_question,
    SHAPE_ORDER,
)


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_matrix_generator_supports_all_difficulties(difficulty):
    question = generate_matrix_question(
        difficulty=difficulty,
        seed=42,
    )

    assert question["difficulty"] == difficulty
    assert question["rule_type"] == "matrix"
    assert len(question["matrix"]) == 2
    assert all(len(row) == 2 for row in question["matrix"])
    assert question["matrix"][1][1] is None


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_matrix_generator_seed_reproducibility(difficulty):
    first = generate_matrix_question(
        difficulty=difficulty,
        seed=42,
    )

    second = generate_matrix_question(
        difficulty=difficulty,
        seed=42,
    )

    assert first == second


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_matrix_generator_answer_follows_shape_order(difficulty):
    question = generate_matrix_question(
        difficulty=difficulty,
        seed=42,
    )

    start_index = question["parameters"]["start_index"]

    expected_answer = SHAPE_ORDER[
        (start_index + 3) % len(SHAPE_ORDER)
    ]

    assert question["correct_answer"] == expected_answer


def test_matrix_generator_rejects_invalid_difficulty():
    with pytest.raises(ValueError):
        generate_matrix_question(
            difficulty="expert",
            seed=42,
        )
