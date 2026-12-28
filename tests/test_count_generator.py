
import pytest

from engine.generator import generate_count_question
from engine.solver import solve_count_question
from engine.option_generator import generate_count_options
from engine.validator import validate_count_question


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_count_question_generated_at_each_difficulty(difficulty):
    question = generate_count_question(
        difficulty=difficulty,
        seed=42,
    )

    assert question["rule_type"] == "count"
    assert question["difficulty"] == difficulty
    assert len(question["sequence"]) >= 2
    assert all(
        isinstance(number, int) and 1 <= number <= 6
        for number in question["sequence"]
    )
    assert solve_count_question(question) == question["correct_answer"]


def test_count_options_have_four_unique_values():
    question = generate_count_question(
        start_count=2,
        step=1,
        sequence_length=3,
        difficulty="easy",
    )

    options = generate_count_options(
        question,
        question["correct_answer"],
        seed=42,
    )

    assert len(options) == 4
    assert len(set(options)) == 4
    assert question["correct_answer"] in options


def test_valid_count_question_passes_validation():
    question = generate_count_question(
        start_count=2,
        step=1,
        sequence_length=3,
        difficulty="easy",
    )

    options = generate_count_options(
        question,
        question["correct_answer"],
        seed=42,
    )

    errors = validate_count_question(
        question,
        options,
        question["correct_answer"],
    )

    assert errors == []

@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_count_seed_reproducibility(difficulty):
    question_1 = generate_count_question(
        difficulty=difficulty,
        seed=42,
    )

    question_2 = generate_count_question(
        difficulty=difficulty,
        seed=42,
    )

    assert question_1 == question_2


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_count_different_seeds(difficulty):
    question_1 = generate_count_question(
        difficulty=difficulty,
        seed=42,
    )

    question_2 = generate_count_question(
        difficulty=difficulty,
        seed=100,
    )

    assert question_1["sequence"] != question_2["sequence"]


def make_valid_count_case():
    question = generate_count_question(
        start_count=2,
        step=1,
        sequence_length=3,
        difficulty="easy",
    )
    options = [5, 1, 2, 3]
    return question, options, 5


def test_count_validator_rejects_non_dictionary():
    assert validate_count_question([], [], 1) == [
        "Question must be a dictionary."
    ]


def test_count_validator_rejects_invalid_sequence():
    question, options, answer = make_valid_count_case()
    question["sequence"] = [2, 7, 4]

    errors = validate_count_question(question, options, answer)

    assert any("Sequence values" in error for error in errors)


def test_count_validator_rejects_invalid_parameters_container():
    question, options, answer = make_valid_count_case()
    question["parameters"] = []

    errors = validate_count_question(question, options, answer)

    assert any("parameters must be a dictionary" in error for error in errors)


@pytest.mark.parametrize(
    ("parameter", "value", "message"),
    [
        ("start_count", 0, "start_count"),
        ("start_count", True, "start_count"),
        ("step", 0, "step"),
        ("step", 6, "step"),
        ("step", True, "step"),
        ("sequence_length", 4, "sequence_length"),
        ("maximum", 5, "maximum"),
    ],
)
def test_count_validator_rejects_invalid_parameters(
    parameter, value, message
):
    question, options, answer = make_valid_count_case()
    question["parameters"][parameter] = value

    errors = validate_count_question(question, options, answer)

    assert any(message in error for error in errors)


def test_count_validator_rejects_inconsistent_sequence():
    question, options, answer = make_valid_count_case()
    question["sequence"][1] = 5

    errors = validate_count_question(question, options, answer)

    assert any("does not match" in error for error in errors)


def test_count_validator_rejects_incorrect_answer():
    question, options, answer = make_valid_count_case()

    errors = validate_count_question(question, options, 4)

    assert any("answer is incorrect" in error for error in errors)


def test_count_validator_rejects_non_list_options():
    question, _, answer = make_valid_count_case()

    errors = validate_count_question(question, None, answer)

    assert any("Options must be provided" in error for error in errors)


def test_count_validator_rejects_wrong_number_of_options():
    question, _, answer = make_valid_count_case()

    errors = validate_count_question(question, [5, 1, 2], answer)

    assert any("exactly four" in error for error in errors)


def test_count_validator_rejects_duplicate_options():
    question, _, answer = make_valid_count_case()

    errors = validate_count_question(question, [5, 1, 1, 3], answer)

    assert any("Duplicate" in error for error in errors)


def test_count_validator_rejects_unhashable_options():
    question, _, answer = make_valid_count_case()

    errors = validate_count_question(question, [5, 1, [], 3], answer)

    assert any("valid count values" in error for error in errors)


def test_count_validator_rejects_invalid_option_values():
    question, _, answer = make_valid_count_case()

    errors = validate_count_question(question, [5, 1, 7, 3], answer)

    assert any("integers from 1 to 6" in error for error in errors)


def test_count_validator_rejects_missing_correct_option():
    question, _, answer = make_valid_count_case()

    errors = validate_count_question(question, [1, 2, 3, 4], answer)

    assert any("exactly once" in error for error in errors)


def test_count_validator_rejects_boolean_correct_answer():
    question, options, _ = make_valid_count_case()

    errors = validate_count_question(question, options, True)

    assert any("answer is incorrect" in error for error in errors)
