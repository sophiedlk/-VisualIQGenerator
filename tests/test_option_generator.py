import pytest

from engine.generator import (
    generate_rotation_question,
    generate_count_question,
    generate_number_question,
)
from engine.solver import (
    solve_rotation_question,
    solve_count_question,
    solve_number_question,
)
from engine.option_generator import generate_options


def test_rotation_options_contain_correct_answer():
    question = generate_rotation_question(
        start_angle=0,
        step_angle=90,
        sequence_length=3,
    )

    answer = solve_rotation_question(question)
    options = generate_options(question, answer, seed=42)

    assert options.count(answer) == 1


def test_rotation_options_are_four_unique_angles():
    question = generate_rotation_question(
        start_angle=45,
        step_angle=90,
        sequence_length=3,
    )

    answer = solve_rotation_question(question)
    options = generate_options(question, answer, seed=42)

    assert len(options) == 4
    assert len(set(options)) == 4
    assert all(
        type(angle) is int and 0 <= angle < 360
        for angle in options
    )


def test_rotation_options_are_reproducible_with_seed():
    question = generate_rotation_question(
        start_angle=0,
        step_angle=90,
        sequence_length=3,
    )

    answer = solve_rotation_question(question)

    first = generate_options(question, answer, seed=42)
    second = generate_options(question, answer, seed=42)

    assert first == second


def test_count_options_are_four_unique_values():
    question = generate_count_question(
        difficulty="medium",
        seed=42,
    )

    answer = solve_count_question(question)
    options = generate_options(question, answer, seed=42)

    assert len(options) == 4
    assert len(set(options)) == 4
    assert options.count(answer) == 1
    assert all(
        type(option) is int and 1 <= option <= 6
        for option in options
    )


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
    options = generate_options(question, answer, seed=42)

    assert len(options) == 4
    assert len(set(options)) == 4
    assert options.count(answer) == 1
    assert all(
        type(option) is int and option > 0
        for option in options
    )


def test_number_options_are_reproducible_with_seed():
    question = generate_number_question(
        pattern="geometric",
        start=2,
        step=2,
        sequence_length=4,
        difficulty="medium",
        seed=42,
    )

    answer = solve_number_question(question)

    first = generate_options(question, answer, seed=42)
    second = generate_options(question, answer, seed=42)

    assert first == second


# Count option generator validation tests

@pytest.mark.parametrize("answer", [0, 7, True, 2.0])
def test_count_options_rejects_invalid_correct_answer(answer):
    question = {
        "parameters": {"step": 1}
    }

    with pytest.raises(ValueError, match="Correct answer"):
        generate_options(
            {**question, "rule_type": "count"},
            answer,
        )


def test_count_options_rejects_invalid_parameters():
    question = {
        "rule_type": "count",
        "parameters": None,
    }

    with pytest.raises(ValueError, match="parameters"):
        generate_options(question, 3)


@pytest.mark.parametrize("step", [0, 6, -6, True, 1.5])
def test_count_options_rejects_invalid_step(step):
    question = {
        "rule_type": "count",
        "parameters": {"step": step},
    }

    with pytest.raises(ValueError, match="valid count step"):
        generate_options(question, 3)


# Number option generator validation tests

@pytest.mark.parametrize("answer", [0, -1, True, 2.5])
def test_number_options_rejects_invalid_correct_answer(answer):
    question = {
        "rule_type": "number",
        "parameters": {"pattern": "arithmetic", "step": 1},
    }

    with pytest.raises(ValueError, match="positive integer"):
        generate_options(question, answer)


def test_number_options_rejects_invalid_parameters():
    question = {
        "rule_type": "number",
        "parameters": None,
    }

    with pytest.raises(ValueError, match="parameters"):
        generate_options(question, 10)


@pytest.mark.parametrize("step", [0, -1, True, 1.5])
def test_number_options_rejects_invalid_step(step):
    question = {
        "rule_type": "number",
        "parameters": {
            "pattern": "arithmetic",
            "step": step,
        },
    }

    with pytest.raises(ValueError, match="positive step"):
        generate_options(question, 10)


def test_number_options_support_increasing_difference():
    question = generate_number_question(
        pattern="increasing_difference",
        start=2,
        step=2,
        sequence_length=4,
        difference_increment=2,
        difficulty="hard",
        seed=42,
    )

    answer = solve_number_question(question)
    options = generate_options(question, answer, seed=42)

    assert len(options) == 4
    assert len(set(options)) == 4
    assert options.count(answer) == 1
    assert all(type(option) is int and option > 0 for option in options)


@pytest.mark.parametrize("increment", [0, -1, True, 1.5])
def test_number_options_rejects_invalid_difference_increment(increment):
    question = {
        "rule_type": "number",
        "parameters": {
            "pattern": "increasing_difference",
            "step": 2,
            "difference_increment": increment,
        },
    }

    with pytest.raises(ValueError, match="difference increment"):
        generate_options(question, 20)


def test_number_options_rejects_unsupported_pattern():
    question = {
        "rule_type": "number",
        "parameters": {
            "pattern": "unsupported",
            "step": 2,
        },
    }

    with pytest.raises(ValueError, match="Unsupported"):
        generate_options(question, 20)


def test_number_options_uses_fallback_distractors():
    question = {
        "rule_type": "number",
        "parameters": {
            "pattern": "arithmetic",
            "step": 1,
        },
    }

    options = generate_options(question, 1, seed=42)

    assert len(options) == 4
    assert len(set(options)) == 4
    assert options.count(1) == 1
    assert all(type(option) is int and option > 0 for option in options)


# Central dispatcher validation tests

def test_generate_options_rejects_non_dictionary_question():
    with pytest.raises(ValueError, match="Question must be a dictionary"):
        generate_options([], 10)


def test_generate_options_rejects_unsupported_rule_type():
    question = {"rule_type": "unknown"}

    with pytest.raises(ValueError, match="Unsupported rule type"):
        generate_options(question, 10)
