import pytest

from engine.generator import generate_number_question
from engine.solver import solve_number_question
from engine.option_generator import generate_number_options


@pytest.mark.parametrize(
    "difficulty, allowed_patterns",
    [
        ("easy", ["arithmetic"]),
        ("medium", ["arithmetic", "geometric"]),
        (
            "hard",
            ["arithmetic", "geometric", "increasing_difference"],
        ),
    ],
)
def test_number_patterns_by_difficulty(difficulty, allowed_patterns):
    for pattern in allowed_patterns:
        question = generate_number_question(
            pattern=pattern,
            difficulty=difficulty,
            seed=42,
        )

        assert question["rule_type"] == "number"
        assert question["difficulty"] == difficulty
        assert question["parameters"]["pattern"] == pattern

        answer = solve_number_question(question)

        assert answer == question["correct_answer"]


@pytest.mark.parametrize(
    "pattern, expected_sequence, expected_answer",
    [
        ("arithmetic", [2, 4, 6, 8], 10),
        ("geometric", [2, 4, 8, 16], 32),
        ("increasing_difference", [2, 4, 8, 14], 22),
    ],
)
def test_number_pattern_sequences(
    pattern,
    expected_sequence,
    expected_answer,
):
    question = generate_number_question(
        pattern=pattern,
        start=2,
        step=2,
        sequence_length=4,
        difference_increment=2,
        difficulty="hard",
        seed=42,
    )

    assert question["sequence"] == expected_sequence
    assert question["correct_answer"] == expected_answer

    assert solve_number_question(question) == expected_answer


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_number_seed_reproducibility(difficulty):
    first = generate_number_question(
        difficulty=difficulty,
        seed=42,
    )

    second = generate_number_question(
        difficulty=difficulty,
        seed=42,
    )

    assert first == second


def test_number_options_are_four_unique_values():
    question = generate_number_question(
        pattern="arithmetic",
        start=2,
        step=3,
        sequence_length=4,
        difficulty="easy",
        seed=42,
    )

    answer = solve_number_question(question)

    options = generate_number_options(
        question,
        answer,
        seed=42,
    )

    assert len(options) == 4
    assert len(set(options)) == 4
    assert options.count(answer) == 1
    assert all(type(option) is int and option > 0 for option in options)

from engine.validator import validate_number_question


def make_valid_number_case():
    question = generate_number_question(
        pattern="arithmetic",
        start=2,
        step=3,
        sequence_length=4,
        difficulty="easy",
    )
    options = [17, 14, 20, 23]
    return question, options, 14


@pytest.mark.parametrize(
    "pattern",
    ["arithmetic", "geometric", "increasing_difference"],
)
def test_number_validator_accepts_valid_questions(pattern):
    question = generate_number_question(
        pattern=pattern,
        start=2,
        step=2,
        sequence_length=4,
        difference_increment=2,
        difficulty="hard",
    )
    answer = solve_number_question(question)
    options = generate_number_options(question, answer, seed=42)

    assert validate_number_question(question, options, answer) == []


def test_number_validator_rejects_non_dictionary():
    assert validate_number_question([], [], 1) == [
        "Question must be a dictionary."
    ]


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("family", "wrong_family", "family"),
        ("rule_type", "wrong_rule", "rule type"),
        ("difficulty", "impossible", "difficulty"),
        ("sequence", [2, 4], "Sequence"),
        ("sequence", [2, 4, 0], "Sequence"),
        ("sequence", [2, True, 6], "Sequence"),
    ],
)
def test_number_validator_rejects_invalid_question_fields(
    field, value, message
):
    question, options, answer = make_valid_number_case()
    question[field] = value

    errors = validate_number_question(question, options, answer)

    assert any(message in error for error in errors)


def test_number_validator_rejects_non_list_options():
    question, _, answer = make_valid_number_case()

    errors = validate_number_question(question, None, answer)

    assert any("four options" in error for error in errors)


def test_number_validator_rejects_wrong_option_count():
    question, _, answer = make_valid_number_case()

    errors = validate_number_question(question, [14, 17, 20], answer)

    assert any("four options" in error for error in errors)


@pytest.mark.parametrize(
    "options",
    [
        [14, 17, 20, 20],
        [14, 17, 20, 0],
        [14, 17, 20, True],
    ],
)
def test_number_validator_rejects_invalid_options(options):
    question, _, answer = make_valid_number_case()

    errors = validate_number_question(question, options, answer)

    assert any(
        "distinct positive integers" in error
        for error in errors
    )


@pytest.mark.parametrize("answer", [0, -1, True, 14.0])
def test_number_validator_rejects_invalid_correct_answer(answer):
    question, options, _ = make_valid_number_case()

    errors = validate_number_question(question, options, answer)

    assert any("positive integer" in error for error in errors)


def test_number_validator_rejects_answer_missing_from_options():
    question, _, answer = make_valid_number_case()

    errors = validate_number_question(
        question, [10, 11, 12, 13], answer
    )

    assert any("exactly once" in error for error in errors)


def test_number_validator_rejects_answer_inconsistent_with_solver():
    question, _, answer = make_valid_number_case()
    wrong_answer = answer + 1
    options = [wrong_answer, 10, 11, 12]

    errors = validate_number_question(
        question, options, wrong_answer
    )

    assert any("does not match the solver" in error for error in errors)

def test_number_validator_rejects_invalid_solver_parameters():
    question, options, answer = make_valid_number_case()
    question["parameters"]["step"] = "invalid"

    errors = validate_number_question(question, options, answer)

    assert any("could not be solved" in error for error in errors)
