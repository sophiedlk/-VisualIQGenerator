

import pytest

from engine.geometry_generator import generate_geometry_question
from engine.geometry_option_generator import generate_geometry_options
from engine.geometry_validator import validate_geometry_question


def create_valid_data(difficulty="easy", seed=42):
    question = generate_geometry_question(
        difficulty=difficulty,
        seed=seed,
    )

    options = generate_geometry_options(
        question["correct_answer"],
        seed=seed,
    )

    return question, options


def test_validator_accepts_valid_questions_for_all_difficulties():
    for difficulty in ("easy", "medium", "hard"):
        question, options = create_valid_data(difficulty)

        assert validate_geometry_question(question, options) == []


def test_validator_rejects_non_dictionary_question():
    errors = validate_geometry_question(None, {})

    assert errors == ["Question must be a dictionary."]


def test_validator_rejects_non_dictionary_options_result():
    question, _ = create_valid_data()

    errors = validate_geometry_question(question, None)

    assert errors == ["Options result must be a dictionary."]


def test_validator_rejects_short_sequence():
    question, options = create_valid_data()
    question["sequence"] = [question["sequence"][0]]

    errors = validate_geometry_question(question, options)

    assert any("at least two" in error for error in errors)


def test_validator_rejects_invalid_sequence_state():
    question, options = create_valid_data()
    question["sequence"][0]["diagonal"] = "invalid"

    errors = validate_geometry_question(question, options)

    assert any("visible figures are invalid" in error for error in errors)


def test_validator_rejects_extra_state_key():
    question, options = create_valid_data()
    question["sequence"][0]["extra"] = True

    errors = validate_geometry_question(question, options)

    assert any("visible figures are invalid" in error for error in errors)


def test_validator_rejects_invalid_answer_structure():
    question, options = create_valid_data()
    question["correct_answer"] = {"diagonal": "none"}

    errors = validate_geometry_question(question, options)

    assert "Correct answer has an invalid structure." in errors


def test_validator_rejects_non_dictionary_parameters():
    question, options = create_valid_data()
    question["parameters"] = None

    errors = validate_geometry_question(question, options)

    assert "Question parameters must be a dictionary." in errors


def test_validator_rejects_invalid_initial_state():
    question, options = create_valid_data()
    question["parameters"]["initial_state"] = None

    errors = validate_geometry_question(question, options)

    assert "Initial state is invalid." in errors


def test_validator_rejects_unknown_rule():
    question, options = create_valid_data()
    question["parameters"]["rule"] = "unknown_rule"

    errors = validate_geometry_question(question, options)

    assert "Question has an unknown rule." in errors


def test_validator_rejects_incorrect_easy_pattern():
    question, options = create_valid_data("easy")
    question["correct_answer"]["diagonal"] = "descending"

    errors = validate_geometry_question(question, options)

    assert "Correct answer does not follow the easy rule." in errors


def test_validator_rejects_invalid_options_result():
    question, _ = create_valid_data()

    errors = validate_geometry_question(
        question,
        {"options": None, "correct_index": 0},
    )

    assert "Exactly four options are required." in errors


def test_validator_rejects_invalid_option_structure():
    question, options = create_valid_data()
    options["options"][0]["diagonal"] = "invalid"

    errors = validate_geometry_question(question, options)

    assert "One or more answer options are invalid." in errors


def test_validator_rejects_duplicate_options():
    question, options = create_valid_data()
    options["options"][0] = options["options"][1].copy()

    errors = validate_geometry_question(question, options)

    assert "Answer options must be unique." in errors


def test_validator_rejects_missing_correct_answer():
    question, options = create_valid_data()

    correct_position = options["correct_index"]

    options["options"][correct_position] = {
        "diagonal": "none",
        "vertical": False,
        "horizontal": False,
    }

    errors = validate_geometry_question(question, options)

    assert "Correct answer must appear exactly once." in errors


@pytest.mark.parametrize("correct_index", [-1, 4, None, True, 1.5])
def test_validator_rejects_invalid_correct_index(correct_index):
    question, options = create_valid_data()
    options["correct_index"] = correct_index

    errors = validate_geometry_question(question, options)

    assert "Correct index must be between 0 and 3." in errors


def test_validator_rejects_wrong_correct_index():
    question, options = create_valid_data()

    correct_position = options["correct_index"]
    options["correct_index"] = (correct_position + 1) % 4

    errors = validate_geometry_question(question, options)

    assert "Correct index does not point to the correct answer." in errors


def test_validator_rejects_easy_sequence_with_invalid_start():
    question, options = create_valid_data("easy", 0)

    question["sequence"][0]["vertical"] = True
    question["parameters"]["initial_state"] = (
        question["sequence"][0].copy()
    )

    errors = validate_geometry_question(question, options)

    assert "Easy sequence must start with an empty figure." in errors


def test_validator_rejects_easy_sequence_without_one_added_line():
    question, options = create_valid_data("easy", 0)

    question["sequence"][1] = question["sequence"][0].copy()

    errors = validate_geometry_question(question, options)

    assert "Second figure must add exactly one straight line." in errors


def test_validator_rejects_easy_sequence_with_invalid_third_figure():
    question, options = create_valid_data("easy", 0)

    question["sequence"][2]["diagonal"] = "ascending"

    errors = validate_geometry_question(question, options)

    assert "Third figure must contain both straight lines only." in errors


def test_validator_rejects_non_alternating_diagonals():
    question, options = create_valid_data("medium", 0)

    question["sequence"][1]["diagonal"] = (
        question["sequence"][0]["diagonal"]
    )

    errors = validate_geometry_question(question, options)

    assert "The second diagonal does not alternate." in errors


def test_validator_rejects_alternating_diagonals_with_changed_lines():
    question, options = create_valid_data("medium", 0)

    question["sequence"][1]["vertical"] = (
        not question["sequence"][1]["vertical"]
    )

    errors = validate_geometry_question(question, options)

    assert "Straight lines must remain unchanged." in errors


def test_validator_rejects_invalid_alternating_straight_lines():
    question, options = create_valid_data("medium", 5)

    question["sequence"][0]["vertical"] = False
    question["sequence"][0]["horizontal"] = False

    question["parameters"]["initial_state"] = (
        question["sequence"][0].copy()
    )

    errors = validate_geometry_question(question, options)

    assert (
        "The first figure must contain exactly one straight line."
        in errors
    )


def test_validator_rejects_broken_diagonal_cycle():
    question, options = create_valid_data("medium", 1)

    question["sequence"][1]["diagonal"] = (
        question["sequence"][0]["diagonal"]
    )

    errors = validate_geometry_question(question, options)

    assert "Visible figures do not follow the diagonal cycle." in errors


def test_validator_rejects_combined_cycle_with_wrong_lines():
    question, options = create_valid_data("hard", 0)

    question["sequence"][1]["vertical"] = not (
        question["sequence"][1]["vertical"]
    )

    errors = validate_geometry_question(question, options)

    assert "Straight lines do not follow their four-state cycle." in errors


def test_validator_rejects_short_easy_sequence():
    question, options = create_valid_data("easy", 0)
    question["sequence"] = question["sequence"][:2]

    errors = validate_geometry_question(question, options)

    assert "Easy questions must have three visible figures." in errors


def test_validator_rejects_short_alternating_diagonal_sequence():
    question, options = create_valid_data("medium", 0)
    question["sequence"] = question["sequence"][:2]

    errors = validate_geometry_question(question, options)

    assert any(
        "Alternating-diagonal questions must have three visible figures."
        in error
        for error in errors
    )


def test_validator_rejects_short_alternating_straight_line_sequence():
    question, options = create_valid_data("medium", 5)
    question["sequence"] = question["sequence"][:2]

    errors = validate_geometry_question(question, options)

    assert any(
        "Alternating-straight-line questions must have three visible figures."
        in error
        for error in errors
    )


def test_validator_rejects_short_combined_cycle_sequence():
    question, options = create_valid_data("hard", 0)
    question["sequence"] = question["sequence"][:3]

    errors = validate_geometry_question(question, options)

    assert any(
        "Combined-cycle questions need at least four visible figures."
        in error
        for error in errors
    )


def test_validator_rejects_initial_state_mismatch():
    question, options = create_valid_data("easy", 0)

    question["parameters"]["initial_state"] = {
        "diagonal": "ascending",
        "vertical": False,
        "horizontal": False,
    }

    errors = validate_geometry_question(question, options)

    assert "Initial state does not match the first visible figure." in errors


def test_expected_next_diagonal_rejects_invalid_value():
    from engine.geometry_validator import _expected_next_diagonal

    assert _expected_next_diagonal("invalid") is None


def test_validator_rejects_third_alternating_diagonal():
    question, options = create_valid_data("medium", 0)

    question["sequence"][2]["diagonal"] = (
        question["sequence"][1]["diagonal"]
    )

    errors = validate_geometry_question(question, options)

    assert "The third diagonal must repeat the first." in errors


def test_validator_rejects_invalid_start_in_alternating_diagonals():
    question, options = create_valid_data("medium", 0)

    question["sequence"][0]["diagonal"] = "none"
    question["parameters"]["initial_state"]["diagonal"] = "none"

    errors = validate_geometry_question(question, options)

    assert "Alternating pattern must start with one diagonal." in errors


def test_validator_rejects_diagonals_in_alternating_straight_lines():
    question, options = create_valid_data("medium", 5)

    question["sequence"][1]["diagonal"] = "ascending"

    errors = validate_geometry_question(question, options)

    assert "Alternating straight lines must not contain diagonals." in errors
def test_validator_rejects_wrong_second_straight_line():
        question, options = create_valid_data("medium", 5)

        question["sequence"][1]["vertical"] = (
            question["sequence"][0]["vertical"]
        )
        question["sequence"][1]["horizontal"] = (
            question["sequence"][0]["horizontal"]
        )

        errors = validate_geometry_question(question, options)

        assert (
            "The second figure must contain exactly the opposite straight line."
            in errors
        )


def test_validator_rejects_third_straight_line_not_repeating_first():
        question, options = create_valid_data("medium", 5)

        question["sequence"][2]["vertical"] = (
            not question["sequence"][0]["vertical"]
        )

        errors = validate_geometry_question(question, options)

        assert "The third figure must repeat the first." in errors


def test_validator_rejects_wrong_alternating_straight_line_answer():
        question, options = create_valid_data("medium", 5)

        question["correct_answer"]["vertical"] = (
            not question["correct_answer"]["vertical"]
        )

        errors = validate_geometry_question(question, options)

        assert (
            "Correct answer does not continue the alternating pattern."
            in errors
        )
def test_validator_rejects_wrong_diagonal_cycle_answer():
            question, options = create_valid_data("medium", 1)

            question["correct_answer"]["diagonal"] = (
                question["sequence"][-1]["diagonal"]
            )

            errors = validate_geometry_question(question, options)

            assert (
                "Correct answer does not continue the diagonal cycle."
                in errors
            )


def test_validator_rejects_wrong_initial_straight_line_state():
            question, options = create_valid_data("hard", 0)

            question["sequence"][0]["vertical"] = True
            question["parameters"]["initial_state"] = (
                question["sequence"][0].copy()
            )

            errors = validate_geometry_question(question, options)

            assert (
                "The first figure does not match the initial straight-line state."
                in errors
            )
def test_validator_rejects_wrong_combined_diagonal_cycle():
                question, options = create_valid_data("hard", 0)

                question["sequence"][1]["diagonal"] = (
                    question["sequence"][0]["diagonal"]
                )

                errors = validate_geometry_question(question, options)

                assert "Diagonals do not follow the four-state cycle." in errors
def test_validator_rejects_wrong_combined_cycle_answer():
                    question, options = create_valid_data("hard", 0)

                    question["correct_answer"]["vertical"] = (
                        not question["correct_answer"]["vertical"]
                    )

                    errors = validate_geometry_question(question, options)

                    assert (
                        "Correct answer does not continue the combined cycle."
                        in errors
                    )
