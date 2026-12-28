
"""Independently solve geometric line-sequence questions."""

VALID_DIAGONALS = {"none", "descending", "ascending", "both"}

DIAGONAL_CYCLE = ("none", "ascending", "both", "descending")

STRAIGHT_LINE_CYCLE = (
    (False, False),
    (True, False),
    (True, True),
    (False, True),
)


def _valid_state(state):
    """Check whether a geometric figure has a valid structure."""
    return (
        isinstance(state, dict)
        and set(state) == {"diagonal", "vertical", "horizontal"}
        and type(state["diagonal"]) is str
        and state["diagonal"] in VALID_DIAGONALS
        and type(state["vertical"]) is bool
        and type(state["horizontal"]) is bool
    )





def _next_diagonal(diagonal):
    index = DIAGONAL_CYCLE.index(diagonal)
    return DIAGONAL_CYCLE[(index + 1) % len(DIAGONAL_CYCLE)]


def _solve_easy_pattern(sequence):
    """Recognize the easy pattern from its visible figures."""
    if len(sequence) != 3:
        return None

    first, second, third = sequence

    empty = {
        "diagonal": "none",
        "vertical": False,
        "horizontal": False,
    }

    both_lines = {
        "diagonal": "none",
        "vertical": True,
        "horizontal": True,
    }

    vertical_added = (
        second["diagonal"] == "none"
        and second["vertical"] is True
        and second["horizontal"] is False
    )

    horizontal_added = (
        second["diagonal"] == "none"
        and second["vertical"] is False
        and second["horizontal"] is True
    )

    if (
        first == empty
        and third == both_lines
        and (vertical_added or horizontal_added)
    ):
        return {
            "success": True,
            "rule": "add_lines_then_ascending_diagonal",
            "answer": {
                "diagonal": "ascending",
                "vertical": True,
                "horizontal": True,
            },
        }

    return None


def _solve_alternating_diagonals(sequence):
    """Recognize alternating ascending and descending diagonals."""
    if len(sequence) != 3:
        return None

    first, second, third = sequence

    if first["diagonal"] not in ("ascending", "descending"):
        return None

    expected_second = (
        "descending"
        if first["diagonal"] == "ascending"
        else "ascending"
    )

    if second["diagonal"] != expected_second:
        return None

    if third["diagonal"] != first["diagonal"]:
        return None

    # The straight-line features must remain unchanged.
    if not (
        first["vertical"] == second["vertical"] == third["vertical"]
        and first["horizontal"] == second["horizontal"] == third["horizontal"]
    ):
        return None

    answer = dict(third)
    answer["diagonal"] = second["diagonal"]

    return {
        "success": True,
        "rule": "alternating_diagonals",
        "answer": answer,
    }


def _solve_alternating_straight_lines(sequence):
    """Recognize alternating vertical and horizontal lines."""
    if len(sequence) != 3:
        return None

    first, second, third = sequence

    # Diagonals must remain absent.
    if any(state["diagonal"] != "none" for state in sequence):
        return None

    first_lines = (first["vertical"], first["horizontal"])
    second_lines = (second["vertical"], second["horizontal"])
    third_lines = (third["vertical"], third["horizontal"])

    if first_lines not in ((True, False), (False, True)):
        return None

    # The second figure must contain exactly the opposite line.
    expected_second = (
        (False, True)
        if first_lines == (True, False)
        else (True, False)
    )

    if second_lines != expected_second:
        return None

    if third_lines != first_lines:
        return None

    answer = dict(third)
    answer["vertical"] = second["vertical"]
    answer["horizontal"] = second["horizontal"]

    return {
        "success": True,
        "rule": "alternating_straight_lines",
        "answer": answer,
    }


def _solve_diagonal_cycle(sequence):
    """Solve a sequence whose diagonals follow a four-state cycle."""

    # At least four visible figures are required to establish
    # a four-state cycle.
    if len(sequence) < 4:
        return None

    for first, second in zip(sequence, sequence[1:]):
        if (
            second["diagonal"] != _next_diagonal(first["diagonal"])
            or first["vertical"] != second["vertical"]
            or first["horizontal"] != second["horizontal"]
        ):
            return None

    answer = dict(sequence[-1])
    answer["diagonal"] = _next_diagonal(answer["diagonal"])

    return {
        "success": True,
        "rule": "diagonal_cycle",
        "answer": answer,
    }


def _solve_combined_cycle(sequence):
    """Solve a sequence with repeating diagonal and straight-line cycles."""
    if len(sequence) < 4:
        return None

    # The first figure must match the initial straight-line state.
    first_lines = (
        sequence[0]["vertical"],
        sequence[0]["horizontal"],
    )

    if first_lines != STRAIGHT_LINE_CYCLE[0]:
        return None

    for index, (first, second) in enumerate(
        zip(sequence, sequence[1:])
    ):
        if second["diagonal"] != _next_diagonal(first["diagonal"]):
            return None

        expected_lines = STRAIGHT_LINE_CYCLE[
            (index + 1) % len(STRAIGHT_LINE_CYCLE)
        ]

        actual_lines = (
            second["vertical"],
            second["horizontal"],
        )

        if actual_lines != expected_lines:
            return None

    answer = dict(sequence[-1])
    answer["diagonal"] = _next_diagonal(answer["diagonal"])

    last_index = len(sequence) % len(STRAIGHT_LINE_CYCLE)

    answer["vertical"], answer["horizontal"] = STRAIGHT_LINE_CYCLE[
        last_index
    ]

    return {
        "success": True,
        "rule": "combined_four_state_cycle",
        "answer": answer,
    }


def solve_geometry_sequence(sequence):
    """
    Infer a supported rule from visible figures and predict the next state.
    The solver does not use the stored answer or rule metadata.
    """
    if not isinstance(sequence, list) or len(sequence) < 2:
        return {
            "success": False,
            "error": "At least two visible figures are required.",
        }

    if not all(_valid_state(state) for state in sequence):
        return {
            "success": False,
            "error": "The sequence contains an invalid figure.",
        }

    # Check specific patterns before general cycles.
    combined_result = _solve_combined_cycle(sequence)
    if combined_result is not None:
        return combined_result

    easy_result = _solve_easy_pattern(sequence)
    if easy_result is not None:
        return easy_result

    alternating_result = _solve_alternating_diagonals(sequence)
    if alternating_result is not None:
        return alternating_result

    straight_result = _solve_alternating_straight_lines(sequence)
    if straight_result is not None:
        return straight_result

    diagonal_result = _solve_diagonal_cycle(sequence)
    if diagonal_result is not None:
        return diagonal_result

    return {
        "success": False,
        "error": "A supported geometric rule was not detected.",
    }
