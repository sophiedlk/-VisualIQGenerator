
import pytest

from engine.solver import (
    solve_rotation_question,
    solve_count_question,
    solve_number_question,
)


# -------------------------
# Rotation Solver
# -------------------------

def test_rotation_solver_valid_sequence():
    question = {
        "sequence": [0, 90, 180],
        "parameters": {"step_angle": 90},
    }

    assert solve_rotation_question(question) == 270


def test_rotation_solver_wraps_angles():
    question = {
        "sequence": [270, 0, 90],
        "parameters": {"step_angle": 90},
    }

    assert solve_rotation_question(question) == 180


@pytest.mark.parametrize(
    "question",
    [
        None,
        [],
        {},
        {"sequence": "invalid"},
        {"sequence": [90]},
        {"sequence": [0, 90, 180], "parameters": []},
    ],
)
def test_rotation_solver_rejects_invalid_questions(question):
    with pytest.raises(ValueError):
        solve_rotation_question(question)


@pytest.mark.parametrize("angle", [-1, 360, 90.5, True, "90", None])
def test_rotation_solver_rejects_invalid_angles(angle):
    question = {
        "sequence": [0, angle],
        "parameters": {"step_angle": 90},
    }

    with pytest.raises(ValueError):
        solve_rotation_question(question)


def test_rotation_solver_rejects_non_constant_steps():
    question = {
        "sequence": [0, 90, 180, 270],
        "parameters": {"step_angle": 60},
    }

    # This sequence actually has constant 90-degree steps.
    question["sequence"] = [0, 90, 200]

    with pytest.raises(ValueError):
        solve_rotation_question(question)


@pytest.mark.parametrize("step", [-1, 360, 90.5, True, "90", None])
def test_rotation_solver_rejects_invalid_declared_step(step):
    question = {
        "sequence": [0, 90, 180],
        "parameters": {"step_angle": step},
    }

    with pytest.raises(ValueError):
        solve_rotation_question(question)


def test_rotation_solver_rejects_mismatched_declared_step():
    question = {
        "sequence": [0, 90, 180],
        "parameters": {"step_angle": 45},
    }

    with pytest.raises(ValueError):
        solve_rotation_question(question)


def test_rotation_solver_supports_zero_rotation():
    question = {
        "sequence": [45, 45, 45],
        "parameters": {"step_angle": 0},
    }

    assert solve_rotation_question(question) == 45


# -------------------------
# Count Solver
# -------------------------

def test_count_solver_valid_sequence():
    question = {
        "sequence": [1, 3, 5],
        "parameters": {"step": 2, "maximum": 6},
    }

    assert solve_count_question(question) == 1


def test_count_solver_supports_negative_step():
    question = {
        "sequence": [5, 4, 3],
        "parameters": {"step": -1, "maximum": 6},
    }

    assert solve_count_question(question) == 2


@pytest.mark.parametrize(
    "question",
    [
        None,
        [],
        {},
        {"sequence": "invalid"},
        {"sequence": [1]},
        {"sequence": [1, 2]},
        {"sequence": [1, 2, 3], "parameters": []},
    ],
)
def test_count_solver_rejects_invalid_questions(question):
    with pytest.raises(ValueError):
        solve_count_question(question)


@pytest.mark.parametrize("value", [0, 7, -1, 2.5, True, "3", None])
def test_count_solver_rejects_invalid_values(value):
    question = {
        "sequence": [1, value],
        "parameters": {"step": 1, "maximum": 6},
    }

    with pytest.raises(ValueError):
        solve_count_question(question)


@pytest.mark.parametrize("step", [0, 6, -6, 7, True, 1.5, "2", None])
def test_count_solver_rejects_invalid_steps(step):
    question = {
        "sequence": [1, 2, 3],
        "parameters": {"step": step, "maximum": 6},
    }

    with pytest.raises(ValueError):
        solve_count_question(question)


@pytest.mark.parametrize("maximum", [5, 7, 0, True, 6.0, "6", None])
def test_count_solver_rejects_invalid_maximum(maximum):
    question = {
        "sequence": [1, 2, 3],
        "parameters": {"step": 1, "maximum": maximum},
    }

    with pytest.raises(ValueError):
        solve_count_question(question)


def test_count_solver_rejects_wrong_sequence_step():
    question = {
        "sequence": [1, 3, 4],
        "parameters": {"step": 2, "maximum": 6},
    }

    with pytest.raises(ValueError):
        solve_count_question(question)


# -------------------------
# Number Solver
# -------------------------

def test_number_solver_arithmetic_pattern():
    question = {
        "rule_type": "number",
        "sequence": [2, 5, 8],
        "parameters": {
            "pattern": "arithmetic",
            "start": 2,
            "step": 3,
            "sequence_length": 3,
        },
    }

    assert solve_number_question(question) == 11


def test_number_solver_geometric_pattern():
    question = {
        "rule_type": "number",
        "sequence": [2, 4, 8],
        "parameters": {
            "pattern": "geometric",
            "start": 2,
            "step": 2,
            "sequence_length": 3,
        },
    }

    assert solve_number_question(question) == 16


def test_number_solver_increasing_difference_pattern():
    question = {
        "rule_type": "number",
        "sequence": [2, 5, 9],
        "parameters": {
            "pattern": "increasing_difference",
            "start": 2,
            "step": 3,
            "sequence_length": 3,
            "difference_increment": 1,
        },
    }

    assert solve_number_question(question) == 14


@pytest.mark.parametrize(
    "question",
    [
        None,
        [],
        {},
        {"rule_type": "other"},
        {"rule_type": "number", "sequence": "invalid"},
        {"rule_type": "number", "sequence": [1, 2]},
        {"rule_type": "number", "sequence": [1, 2, 3]},
        {
            "rule_type": "number",
            "sequence": [1, 2, 3],
            "parameters": [],
        },
    ],
)
def test_number_solver_rejects_invalid_questions(question):
    with pytest.raises(ValueError):
        solve_number_question(question)


@pytest.mark.parametrize("value", [0, -1, 1.5, True, "2", None])
def test_number_solver_rejects_invalid_sequence_values(value):
    question = {
        "rule_type": "number",
        "sequence": [1, 2, value],
        "parameters": {
            "pattern": "arithmetic",
            "start": 1,
            "step": 1,
            "sequence_length": 3,
        },
    }

    with pytest.raises(ValueError):
        solve_number_question(question)


@pytest.mark.parametrize(
    "parameters",
    [
        {"pattern": "arithmetic", "start": 0, "step": 1, "sequence_length": 3},
        {"pattern": "arithmetic", "start": 1, "step": 0, "sequence_length": 3},
        {"pattern": "arithmetic", "start": 1, "step": 1, "sequence_length": 2},
        {"pattern": "arithmetic", "start": 1.5, "step": 1, "sequence_length": 3},
        {"pattern": "arithmetic", "start": 1, "step": True, "sequence_length": 3},
    ],
)
def test_number_solver_rejects_invalid_parameters(parameters):
    question = {
        "rule_type": "number",
        "sequence": [1, 2, 3],
        "parameters": parameters,
    }

    with pytest.raises(ValueError):
        solve_number_question(question)


def test_number_solver_rejects_invalid_difference_increment():
    question = {
        "rule_type": "number",
        "sequence": [2, 5, 9],
        "parameters": {
            "pattern": "increasing_difference",
            "start": 2,
            "step": 3,
            "sequence_length": 3,
            "difference_increment": 0,
        },
    }

    with pytest.raises(ValueError):
        solve_number_question(question)


def test_number_solver_rejects_unsupported_pattern():
    question = {
        "rule_type": "number",
        "sequence": [1, 2, 3],
        "parameters": {
            "pattern": "unsupported",
            "start": 1,
            "step": 1,
            "sequence_length": 3,
        },
    }

    with pytest.raises(ValueError):
        solve_number_question(question)


def test_number_solver_rejects_sequence_mismatch():
    question = {
        "rule_type": "number",
        "sequence": [1, 3, 8],
        "parameters": {
            "pattern": "arithmetic",
            "start": 1,
            "step": 2,
            "sequence_length": 3,
        },
    }

    with pytest.raises(ValueError):
        solve_number_question(question)
