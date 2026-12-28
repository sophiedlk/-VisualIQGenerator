
from engine.generator import generate_rotation_question
from engine.solver import solve_rotation_question


def test_generated_rotation_question():
    question = generate_rotation_question(
        start_angle=0,
        step_angle=90,
        sequence_length=4
    )

    assert question["sequence"] == [0, 90, 180, 270]
    assert solve_rotation_question(question) == 0


def test_custom_rotation_question():
    question = generate_rotation_question(
        start_angle=45,
        step_angle=90,
        sequence_length=3
    )

    assert question["sequence"] == [45, 135, 225]
    assert solve_rotation_question(question) == 315


if __name__ == "__main__":
    test_generated_rotation_question()
    test_custom_rotation_question()

    print("Generator and solver tests passed!")


import pytest

from engine.generator import generate_rotation_question


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_all_difficulty_levels(difficulty):
    question = generate_rotation_question(
        difficulty=difficulty
    )

    assert question["difficulty"] == difficulty
    assert len(question["sequence"]) >= 2
    assert all(
        0 <= angle < 360
        for angle in question["sequence"]
    )
    assert question["rule_type"] == "rotation"
    @pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
    def test_rotation_seed_reproducibility(difficulty):
        question_1 = generate_rotation_question(
            difficulty=difficulty,
            seed=42
        )

        question_2 = generate_rotation_question(
            difficulty=difficulty,
            seed=42
        )

        assert question_1 == question_2


    @pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
    def test_rotation_different_seeds(difficulty):
        question_1 = generate_rotation_question(
            difficulty=difficulty,
            seed=42
        )

        question_2 = generate_rotation_question(
            difficulty=difficulty,
            seed=100
        )

        assert question_1["sequence"] != question_2["sequence"]
