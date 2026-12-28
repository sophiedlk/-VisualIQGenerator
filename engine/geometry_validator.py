
"""Validate generated geometric sequence questions."""

from engine.geometry_solver import solve_geometry_sequence


VALID_DIAGONALS = {"none", "descending", "ascending", "both"}

DIAGONAL_CYCLE = ("none", "ascending", "both", "descending")

STRAIGHT_LINE_CYCLE = (
    (False, False),
    (True, False),
    (True, True),
    (False, True),
)

VALID_RULES = {
    "add_lines_then_ascending_diagonal",
    "diagonal_cycle",
    "combined_four_state_cycle",
    "alternating_diagonals",
    "alternating_straight_lines",
}


def _is_valid_state(state):
    """Check the structure of a geometric figure."""
    return (
        isinstance(state, dict)
        and set(state) == {"diagonal", "vertical", "horizontal"}
        and type(state["diagonal"]) is str
        and state["diagonal"] in VALID_DIAGONALS
        and type(state["vertical"]) is bool
        and type(state["horizontal"]) is bool
    )


def _state_key(state):
    return (
        state["diagonal"],
        state["vertical"],
        state["horizontal"],
    )


def _expected_next_diagonal(diagonal):
    if diagonal not in DIAGONAL_CYCLE:
        return None

    index = DIAGONAL_CYCLE.index(diagonal)
    return DIAGONAL_CYCLE[(index + 1) % len(DIAGONAL_CYCLE)]


def _validate_easy(sequence, answer, errors):
    """Validate the easy line-addition pattern."""
    if len(sequence) != 3:
        errors.append("Easy questions must have three visible figures.")
        return

    first, second, third = sequence

    empty = {
        "diagonal": "none",
        "vertical": False,
        "horizontal": False,
    }

    if first != empty:
        errors.append("Easy sequence must start with an empty figure.")

    vertical_added = (
        second["diagonal"] == first["diagonal"]
        and not first["vertical"]
        and second["vertical"]
        and first["horizontal"] == second["horizontal"]
    )

    horizontal_added = (
        second["diagonal"] == first["diagonal"]
        and not first["horizontal"]
        and second["horizontal"]
        and first["vertical"] == second["vertical"]
    )

    if not (vertical_added or horizontal_added):
        errors.append("Second figure must add exactly one straight line.")

    if (
        third["diagonal"] != "none"
        or not third["vertical"]
        or not third["horizontal"]
    ):
        errors.append("Third figure must contain both straight lines only.")

    expected_answer = {
        "diagonal": "ascending",
        "vertical": True,
        "horizontal": True,
    }

    if _state_key(answer) != _state_key(expected_answer):
        errors.append("Correct answer does not follow the easy rule.")


def _validate_alternating_diagonals(sequence, answer, errors):
    """Validate alternating ascending and descending diagonals."""
    if len(sequence) != 3:
        errors.append(
            "Alternating-diagonal questions must have three visible figures."
        )
        return

    first, second, third = sequence

    if first["diagonal"] not in ("ascending", "descending"):
        errors.append("Alternating pattern must start with one diagonal.")
        return

    expected_second = (
        "descending"
        if first["diagonal"] == "ascending"
        else "ascending"
    )

    if second["diagonal"] != expected_second:
        errors.append("The second diagonal does not alternate.")

    if third["diagonal"] != first["diagonal"]:
        errors.append("The third diagonal must repeat the first.")

    if not (
        first["vertical"] == second["vertical"] == third["vertical"]
        and first["horizontal"] == second["horizontal"] == third["horizontal"]
    ):
        errors.append("Straight lines must remain unchanged.")

    expected_answer = dict(third)
    expected_answer["diagonal"] = second["diagonal"]

    if _state_key(answer) != _state_key(expected_answer):
        errors.append("Correct answer does not continue the alternating pattern.")


def _validate_alternating_straight_lines(sequence, answer, errors):
    """Validate alternating vertical and horizontal lines."""
    if len(sequence) != 3:
        errors.append(
            "Alternating-straight-line questions must have three visible figures."
        )
        return

    first, second, third = sequence

    if any(state["diagonal"] != "none" for state in sequence):
        errors.append("Alternating straight lines must not contain diagonals.")
        return

    first_lines = (first["vertical"], first["horizontal"])
    second_lines = (second["vertical"], second["horizontal"])
    third_lines = (third["vertical"], third["horizontal"])

    if first_lines not in ((True, False), (False, True)):
        errors.append("The first figure must contain exactly one straight line.")
        return

    expected_second = (
        (False, True)
        if first_lines == (True, False)
        else (True, False)
    )

    if second_lines != expected_second:
        errors.append(
            "The second figure must contain exactly the opposite straight line."
        )

    if third_lines != first_lines:
        errors.append("The third figure must repeat the first.")

    expected_answer = dict(third)
    expected_answer["vertical"] = second["vertical"]
    expected_answer["horizontal"] = second["horizontal"]

    if _state_key(answer) != _state_key(expected_answer):
        errors.append("Correct answer does not continue the alternating pattern.")


def _validate_diagonal_cycle(sequence, answer, errors):
    """Validate a diagonal-only four-state cycle."""
    for first, second in zip(sequence, sequence[1:]):
        if (
            second["diagonal"] != _expected_next_diagonal(first["diagonal"])
            or first["vertical"] != second["vertical"]
            or first["horizontal"] != second["horizontal"]
        ):
            errors.append("Visible figures do not follow the diagonal cycle.")
            return

    expected_answer = dict(sequence[-1])
    expected_answer["diagonal"] = _expected_next_diagonal(
        sequence[-1]["diagonal"]
    )

    if _state_key(expected_answer) != _state_key(answer):
        errors.append("Correct answer does not continue the diagonal cycle.")


def _validate_combined_cycle(sequence, answer, errors):
    """Validate diagonal and straight-line cycles together."""
    if len(sequence) < 4:
        errors.append(
            "Combined-cycle questions need at least four visible figures."
        )
        return

    first_lines = (
        sequence[0]["vertical"],
        sequence[0]["horizontal"],
    )

    if first_lines != STRAIGHT_LINE_CYCLE[0]:
        errors.append(
            "The first figure does not match the initial straight-line state."
        )
        return

    for index, (first, second) in enumerate(
        zip(sequence, sequence[1:])
    ):
        if second["diagonal"] != _expected_next_diagonal(
            first["diagonal"]
        ):
            errors.append("Diagonals do not follow the four-state cycle.")
            return

        expected_lines = STRAIGHT_LINE_CYCLE[
            (index + 1) % len(STRAIGHT_LINE_CYCLE)
        ]

        actual_lines = (
            second["vertical"],
            second["horizontal"],
        )

        if actual_lines != expected_lines:
            errors.append(
                "Straight lines do not follow their four-state cycle."
            )
            return

    expected_answer = dict(sequence[-1])

    expected_answer["diagonal"] = _expected_next_diagonal(
        sequence[-1]["diagonal"]
    )

    next_line_index = len(sequence) % len(STRAIGHT_LINE_CYCLE)

    (
        expected_answer["vertical"],
        expected_answer["horizontal"],
    ) = STRAIGHT_LINE_CYCLE[next_line_index]

    if _state_key(expected_answer) != _state_key(answer):
        errors.append(
            "Correct answer does not continue the combined cycle."
        )


def validate_geometry_question(question, options_result):
    """Return validation errors; an empty list means all checks passed."""
    errors = []

    if not isinstance(question, dict):
        return ["Question must be a dictionary."]

    if not isinstance(options_result, dict):
        return ["Options result must be a dictionary."]

    sequence = question.get("sequence")
    answer = question.get("correct_answer")
    parameters = question.get("parameters")

    valid_sequence = (
        isinstance(sequence, list)
        and len(sequence) >= 2
        and all(_is_valid_state(state) for state in sequence)
    )

    if not isinstance(sequence, list) or len(sequence) < 2:
        errors.append("Question must contain at least two visible figures.")
    elif not all(_is_valid_state(state) for state in sequence):
        errors.append("One or more visible figures are invalid.")

    if not _is_valid_state(answer):
        errors.append("Correct answer has an invalid structure.")

    if not isinstance(parameters, dict):
        errors.append("Question parameters must be a dictionary.")
    else:
        rule = parameters.get("rule")
        initial_state = parameters.get("initial_state")

        if valid_sequence:
            if not _is_valid_state(initial_state):
                errors.append("Initial state is invalid.")
            elif _state_key(initial_state) != _state_key(sequence[0]):
                errors.append(
                    "Initial state does not match the first visible figure."
                )

        if rule not in VALID_RULES:
            errors.append("Question has an unknown rule.")
        elif valid_sequence and _is_valid_state(answer):
            if rule == "add_lines_then_ascending_diagonal":
                _validate_easy(sequence, answer, errors)

            elif rule == "alternating_diagonals":
                _validate_alternating_diagonals(sequence, answer, errors)

            elif rule == "alternating_straight_lines":
                _validate_alternating_straight_lines(sequence, answer, errors)

            elif rule == "diagonal_cycle":
                _validate_diagonal_cycle(sequence, answer, errors)

            elif rule == "combined_four_state_cycle":
                _validate_combined_cycle(sequence, answer, errors)

    # Independently verify the answer using the geometry solver.
    if valid_sequence and _is_valid_state(answer):
        solver_result = solve_geometry_sequence(sequence)

        if not solver_result.get("success"):
            errors.append(
                "The independent solver could not solve this sequence."
            )
        elif (
            not _is_valid_state(solver_result.get("answer"))
            or _state_key(solver_result["answer"]) != _state_key(answer)
        ):
            errors.append(
                "The independent solver disagrees with the correct answer."
            )

    # Validate answer options.
    options = options_result.get("options")
    correct_index = options_result.get("correct_index")

    if not isinstance(options, list) or len(options) != 4:
        errors.append("Exactly four options are required.")
    elif not all(_is_valid_state(option) for option in options):
        errors.append("One or more answer options are invalid.")
    else:
        keys = [_state_key(option) for option in options]

        if len(set(keys)) != 4:
            errors.append("Answer options must be unique.")

        if _is_valid_state(answer) and keys.count(_state_key(answer)) != 1:
            errors.append("Correct answer must appear exactly once.")

        if type(correct_index) is not int or not 0 <= correct_index < 4:
            errors.append("Correct index must be between 0 and 3.")
        elif _is_valid_state(answer) and keys[correct_index] != _state_key(answer):
            errors.append("Correct index does not point to the correct answer.")

    return errors
