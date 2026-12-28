import pytest

from engine.matrix_generator import generate_matrix_question
from engine.matrix_option_generator import generate_matrix_options
from engine.matrix_validator import validate_matrix_question


def create_valid_data():
    question = generate_matrix_question(difficulty="easy", seed=10)
    options = generate_matrix_options(
        question["correct_answer"],
        seed=10
    )
    return question, options


def test_valid_matrix_question_returns_no_errors():
    question, options = create_valid_data()

    errors = validate_matrix_question(question, options)

    assert errors == []


def test_validator_rejects_non_dictionary_question():
    errors = validate_matrix_question(None, [])

    assert "Question must be a dictionary." in errors


def test_validator_rejects_invalid_family():
    question, options = create_valid_data()
    question["family"] = "invalid"

    errors = validate_matrix_question(question, options)

    assert "Invalid question family." in errors


def test_validator_rejects_invalid_rule_type():
    question, options = create_valid_data()
    question["rule_type"] = "invalid"

    errors = validate_matrix_question(question, options)

    assert "Invalid rule type." in errors


def test_validator_rejects_invalid_difficulty():
    question, options = create_valid_data()
    question["difficulty"] = "extreme"

    errors = validate_matrix_question(question, options)

    assert "Invalid difficulty." in errors


def test_validator_rejects_invalid_matrix_dimensions():
    question, options = create_valid_data()
    question["matrix"] = [["triangle", "circle"]]

    errors = validate_matrix_question(question, options)

    assert "Matrix must be a 2x2 list." in errors


def test_validator_rejects_nonempty_missing_cell():
    question, options = create_valid_data()
    question["matrix"][1][1] = "square"

    errors = validate_matrix_question(question, options)

    assert "The bottom-right cell must be missing." in errors


def test_validator_rejects_unknown_shape():
    question, options = create_valid_data()
    question["matrix"][0][0] = "unknown"

    errors = validate_matrix_question(question, options)

    assert "Matrix contains an unknown shape." in errors


def test_validator_rejects_wrong_stored_answer():
    question, options = create_valid_data()
    question["correct_answer"] = "unknown"

    errors = validate_matrix_question(question, options)

    assert "Stored answer does not match solver answer." in errors


def test_validator_rejects_non_list_options():
    question, _ = create_valid_data()

    errors = validate_matrix_question(question, None)

    assert "Options must be a list." in errors


def test_validator_rejects_wrong_number_of_options():
    question, options = create_valid_data()

    errors = validate_matrix_question(question, options[:3])

    assert "There must be exactly four options." in errors


def test_validator_rejects_duplicate_options():
    question, options = create_valid_data()
    options[0] = options[1]

    errors = validate_matrix_question(question, options)

    assert "Options must be unique." in errors


def test_validator_rejects_unknown_option():
    question, options = create_valid_data()
    options[0] = "unknown"

    errors = validate_matrix_question(question, options)

    assert "Options contain an unknown shape." in errors


def test_validator_rejects_unhashable_option():
    question, options = create_valid_data()
    options[0] = ["triangle"]

    errors = validate_matrix_question(question, options)

    assert "Options contain an unknown shape." in errors
