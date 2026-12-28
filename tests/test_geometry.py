
import pytest

from engine.geometry_generator import (
    generate_geometry_question,
    _validate_state,
    _make_question,
)
from engine.geometry_solver import solve_geometry_sequence
from engine.geometry_option_generator import generate_geometry_options
from engine.geometry_validator import validate_geometry_question


def test_all_difficulties_generate_valid_questions():
    for difficulty in ("easy", "medium", "hard"):
        question = generate_geometry_question(
            difficulty=difficulty,
            seed=42,
        )

        options = generate_geometry_options(
            question["correct_answer"],
            seed=42,
        )

        errors = validate_geometry_question(question, options)

        assert errors == []


def test_solver_matches_generator_answer():
    for difficulty in ("easy", "medium", "hard"):
        question = generate_geometry_question(
            difficulty=difficulty,
            seed=42,
        )

        result = solve_geometry_sequence(question["sequence"])

        assert result["success"] is True
        assert result["answer"] == question["correct_answer"]


def test_options_are_unique_and_include_answer_once():
    question = generate_geometry_question(
        difficulty="easy",
        seed=42,
    )

    result = generate_geometry_options(
        question["correct_answer"],
        seed=42,
    )

    options = result["options"]

    assert len(options) == 4

    assert len({
        (
            option["diagonal"],
            option["vertical"],
            option["horizontal"],
        )
        for option in options
    }) == 4

    assert sum(
        option == question["correct_answer"]
        for option in options
    ) == 1


def test_solver_detects_alternating_straight_lines():
    sequence = [
        {
            "diagonal": "none",
            "vertical": True,
            "horizontal": False,
        },
        {
            "diagonal": "none",
            "vertical": False,
            "horizontal": True,
        },
        {
            "diagonal": "none",
            "vertical": True,
            "horizontal": False,
        },
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is True
    assert result["answer"] == {
        "diagonal": "none",
        "vertical": False,
        "horizontal": True,
    }


def test_solver_rejects_invalid_straight_line_alternation():
    sequence = [
        {
            "diagonal": "none",
            "vertical": True,
            "horizontal": False,
        },
        {
            "diagonal": "none",
            "vertical": True,
            "horizontal": True,
        },
        {
            "diagonal": "none",
            "vertical": True,
            "horizontal": False,
        },
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False


def test_solver_rejects_combined_cycle_with_invalid_initial_state():
    sequence = [
        {
            "diagonal": "none",
            "vertical": True,
            "horizontal": True,
        },
        {
            "diagonal": "ascending",
            "vertical": True,
            "horizontal": False,
        },
        {
            "diagonal": "both",
            "vertical": True,
            "horizontal": True,
        },
        {
            "diagonal": "descending",
            "vertical": False,
            "horizontal": True,
        },
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False


def test_validator_rejects_invalid_initial_state():
    question = generate_geometry_question(
        difficulty="easy",
        seed=42,
    )

    options = generate_geometry_options(
        question["correct_answer"],
        seed=42,
    )

    question["parameters"]["initial_state"] = {
        "diagonal": "descending",
        "vertical": False,
        "horizontal": False,
    }

    errors = validate_geometry_question(question, options)

    assert any("Initial state" in error for error in errors)


def test_validator_accepts_matching_initial_state():
    question = generate_geometry_question(
        difficulty="easy",
        seed=42,
    )

    options = generate_geometry_options(
        question["correct_answer"],
        seed=42,
    )

    errors = validate_geometry_question(question, options)

    assert errors == []


def test_solver_rejects_short_diagonal_cycle():
    sequence = [
        {
            "diagonal": "none",
            "vertical": False,
            "horizontal": False,
        },
        {
            "diagonal": "ascending",
            "vertical": False,
            "horizontal": False,
        },
        {
            "diagonal": "both",
            "vertical": False,
            "horizontal": False,
        },
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False

def test_all_medium_generation_rules_are_covered():
    expected_rules = {
        "diagonal_cycle",
        "alternating_diagonals",
        "alternating_straight_lines",
    }

    generated_rules = set()

    for seed in range(30):
        question = generate_geometry_question(
            difficulty="medium",
            seed=seed,
        )

        generated_rules.add(question["parameters"]["rule"])

        result = solve_geometry_sequence(question["sequence"])

        assert result["success"] is True
        assert result["answer"] == question["correct_answer"]

        options = generate_geometry_options(
            question["correct_answer"],
            seed=seed,
        )

        assert validate_geometry_question(question, options) == []

    assert generated_rules == expected_rules


def test_easy_generation_covers_both_line_orders():
    observed_orders = set()

    for seed in range(30):
        question = generate_geometry_question(
            difficulty="easy",
            seed=seed,
        )

        first_state = question["sequence"][1]

        observed_orders.add((
            first_state["vertical"],
            first_state["horizontal"],
        ))

    assert observed_orders == {
        (True, False),
        (False, True),
    }


def test_geometry_generation_is_reproducible():
    for difficulty in ("easy", "medium", "hard"):
        first = generate_geometry_question(
            difficulty=difficulty,
            seed=123,
        )

        second = generate_geometry_question(
            difficulty=difficulty,
            seed=123,
        )

        assert first == second


def test_geometry_generator_rejects_invalid_difficulty():
    with pytest.raises(ValueError):
        generate_geometry_question(
            difficulty="invalid",
            seed=42,
        )


@pytest.mark.parametrize(
    "state",
    [
        None,
        [],
        {"diagonal": "none", "vertical": False},
        {"diagonal": 1, "vertical": False, "horizontal": False},
        {"diagonal": "invalid", "vertical": False, "horizontal": False},
        {"diagonal": "none", "vertical": 1, "horizontal": False},
        {"diagonal": "none", "vertical": False, "horizontal": 1},
    ],
)
def test_validate_state_rejects_invalid_states(state):
    with pytest.raises(ValueError):
        _validate_state(state)


def test_make_question_rejects_fewer_than_three_states():
    states = [
        {
            "diagonal": "none",
            "vertical": False,
            "horizontal": False,
        },
        {
            "diagonal": "ascending",
            "vertical": False,
            "horizontal": False,
        },
    ]

    with pytest.raises(ValueError, match="at least three states"):
        _make_question(
            difficulty="easy",
            states=states,
            rule="test_rule",
            explanation="Test explanation",
        )
