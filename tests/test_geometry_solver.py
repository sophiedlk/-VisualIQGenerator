
import pytest

from engine.geometry_solver import solve_geometry_sequence


def state(diagonal="none", vertical=False, horizontal=False):
    return {
        "diagonal": diagonal,
        "vertical": vertical,
        "horizontal": horizontal,
    }


def test_solver_rejects_non_list_sequence():
    result = solve_geometry_sequence("invalid")

    assert result["success"] is False


def test_solver_rejects_sequence_with_less_than_two_figures():
    result = solve_geometry_sequence([state()])

    assert result["success"] is False


@pytest.mark.parametrize(
    "invalid_state",
    [
        None,
        "invalid",
        {},
        {"diagonal": "unknown", "vertical": False, "horizontal": False},
        {"diagonal": "none", "vertical": 1, "horizontal": False},
        {"diagonal": "none", "vertical": False, "horizontal": 0},
        {
            "diagonal": "none",
            "vertical": False,
            "horizontal": False,
            "extra": True,
        },
    ],
)
def test_solver_rejects_invalid_figures(invalid_state):
    result = solve_geometry_sequence([state(), invalid_state])

    assert result["success"] is False
    assert "invalid figure" in result["error"]


def test_solver_detects_easy_pattern():
    sequence = [
        state(),
        state(vertical=True),
        state(vertical=True, horizontal=True),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is True
    assert result["rule"] == "add_lines_then_ascending_diagonal"
    assert result["answer"] == state(
        diagonal="ascending",
        vertical=True,
        horizontal=True,
    )


def test_solver_rejects_invalid_easy_pattern():
    sequence = [
        state(),
        state(vertical=True),
        state(vertical=True),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False


def test_solver_detects_alternating_diagonals():
    sequence = [
        state("ascending", True, False),
        state("descending", True, False),
        state("ascending", True, False),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is True
    assert result["rule"] == "alternating_diagonals"
    assert result["answer"] == state("descending", True, False)


def test_solver_rejects_alternating_diagonals_with_changed_lines():
    sequence = [
        state("ascending", True, False),
        state("descending", False, False),
        state("ascending", True, False),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False


def test_solver_detects_alternating_straight_lines():
    sequence = [
        state(vertical=True),
        state(horizontal=True),
        state(vertical=True),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is True
    assert result["rule"] == "alternating_straight_lines"
    assert result["answer"] == state(horizontal=True)


def test_solver_rejects_invalid_straight_line_pattern():
    sequence = [
        state(vertical=True),
        state(vertical=True, horizontal=True),
        state(vertical=True),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False


def test_solver_detects_diagonal_cycle():
    sequence = [
        state("none", True, False),
        state("ascending", True, False),
        state("both", True, False),
        state("descending", True, False),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is True
    assert result["rule"] == "diagonal_cycle"
    assert result["answer"] == state("none", True, False)


def test_solver_rejects_diagonal_cycle_with_changed_lines():
    sequence = [
        state("none", True, False),
        state("ascending", True, False),
        state("both", False, False),
        state("descending", True, False),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False


def test_solver_detects_combined_cycle():
    sequence = [
        state("none"),
        state("ascending", True, False),
        state("both", True, True),
        state("descending", False, True),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is True
    assert result["rule"] == "combined_four_state_cycle"
    assert result["answer"] == state("none")


def test_solver_rejects_combined_cycle_with_invalid_initial_state():
    sequence = [
        state("none", True, False),
        state("ascending", True, False),
        state("both", True, True),
        state("descending", False, True),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False


def test_solver_rejects_unsupported_pattern():
    sequence = [
        state("none"),
        state("both"),
        state("descending", True, False),
    ]

    result = solve_geometry_sequence(sequence)

    assert result["success"] is False
    assert "not detected" in result["error"]
def test_rejects_alternating_diagonals_with_wrong_second_diagonal():
        sequence = [
            state("ascending", True, False),
            state("ascending", True, False),
            state("ascending", True, False),
        ]

        result = solve_geometry_sequence(sequence)

        assert result["success"] is False


def test_rejects_alternating_diagonals_when_third_does_not_repeat_first():
        sequence = [
            state("ascending", True, False),
            state("descending", True, False),
            state("both", True, False),
        ]

        result = solve_geometry_sequence(sequence)

        assert result["success"] is False


def test_rejects_straight_line_pattern_when_third_does_not_repeat_first():
        sequence = [
            state(vertical=True),
            state(horizontal=True),
            state(horizontal=True),
        ]

        result = solve_geometry_sequence(sequence)

        assert result["success"] is False


def test_rejects_combined_cycle_with_wrong_diagonal_transition():
        sequence = [
            state("none"),
            state("ascending", True, False),
            state("ascending", True, True),
            state("descending", False, True),
        ]

        result = solve_geometry_sequence(sequence)

        assert result["success"] is False


def test_rejects_combined_cycle_with_wrong_straight_line_transition():
        sequence = [
            state("none"),
            state("ascending", True, False),
            state("both", True, True),
            state("descending", True, True),
        ]

        result = solve_geometry_sequence(sequence)

        assert result["success"] is False
