
from engine.rules import (
    arithmetic_at,
    geometric_at,
    increasing_difference_at,
)
"""حل مستقل سؤال‌های چرخش تصویری."""


def solve_rotation_question(question):
    """پاسخ سؤال چرخش را از روی دنباله محاسبه می‌کند."""

    if not isinstance(question, dict):
        raise ValueError("Question must be a dictionary.")

    sequence = question.get("sequence")

    if not isinstance(sequence, list):
        raise ValueError("Question sequence must be a list.")

    if len(sequence) < 2:
        raise ValueError("At least two observed angles are required.")

    if any(
        type(angle) is not int or not 0 <= angle < 360
        for angle in sequence
    ):
        raise ValueError(
            "Sequence angles must be integers from 0 to 359."
        )

    observed_steps = [
        (sequence[index + 1] - sequence[index]) % 360
        for index in range(len(sequence) - 1)
    ]

    if len(set(observed_steps)) != 1:
        raise ValueError(
            "The sequence does not follow a constant rotation step."
        )

    step_angle = observed_steps[0]

    parameters = question.get("parameters")

    if not isinstance(parameters, dict):
        raise ValueError("Question parameters must be a dictionary.")

    declared_step = parameters.get("step_angle")

    if (
        type(declared_step) is not int
        or not 0 <= declared_step < 360
    ):
        raise ValueError(
            "The declared rotation step must be an integer from 0 to 359."
        )

    if declared_step != step_angle:
        raise ValueError(
            "The declared rotation step does not match the sequence."
        )

    return (sequence[-1] + step_angle) % 360


def solve_count_question(question):
    """پاسخ سؤال تغییر تعداد را مستقل از پاسخ ذخیره‌شده محاسبه می‌کند."""

    if not isinstance(question, dict):
        raise ValueError("Question must be a dictionary.")

    sequence = question.get("sequence")

    if not isinstance(sequence, list) or len(sequence) < 2:
        raise ValueError(
            "At least two observed count values are required."
        )

    if any(
        type(value) is not int or not 1 <= value <= 6
        for value in sequence
    ):
        raise ValueError(
            "Sequence values must be integers from 1 to 6."
        )

    parameters = question.get("parameters")

    if not isinstance(parameters, dict):
        raise ValueError("Question parameters must be a dictionary.")

    step = parameters.get("step")
    maximum = parameters.get("maximum", 6)

    if type(step) is not int or step == 0 or abs(step) >= 6:
        raise ValueError("The declared count step is invalid.")

    if type(maximum) is not int or maximum != 6:
        raise ValueError("The maximum count must be 6.")

    observed_steps = [
        (sequence[index + 1] - sequence[index]) % maximum
        for index in range(len(sequence) - 1)
    ]

    expected_step = step % maximum

    if any(value != expected_step for value in observed_steps):
        raise ValueError(
            "The sequence does not follow its declared count step."
        )

    return ((sequence[-1] - 1 + step) % maximum) + 1


def solve_number_question(question):
    """Independently solve a supported number-sequence question."""

    if not isinstance(question, dict):
        raise ValueError("Question must be a dictionary.")

    if question.get("rule_type") != "number":
        raise ValueError("Question rule type must be 'number'.")

    sequence = question.get("sequence")

    if (
        not isinstance(sequence, list)
        or len(sequence) < 3
    ):
        raise ValueError(
            "At least three observed numbers are required."
        )

    if any(
        type(value) is not int or value < 1
        for value in sequence
    ):
        raise ValueError(
            "Sequence values must be positive integers."
        )

    parameters = question.get("parameters")

    if not isinstance(parameters, dict):
        raise ValueError("Question parameters must be a dictionary.")

    pattern = parameters.get("pattern")
    start = parameters.get("start")
    step = parameters.get("step")
    sequence_length = parameters.get("sequence_length")
    difference_increment = parameters.get("difference_increment")

    if (
        type(start) is not int
        or start < 1
        or type(step) is not int
        or step < 1
        or type(sequence_length) is not int
        or sequence_length != len(sequence)
    ):
        raise ValueError("Invalid number-sequence parameters.")

    if pattern == "arithmetic":
        term_at = lambda index: arithmetic_at(start, step, index)

    elif pattern == "geometric":
        term_at = lambda index: geometric_at(start, step, index)

    elif pattern == "increasing_difference":
        if (
            type(difference_increment) is not int
            or difference_increment < 1
        ):
            raise ValueError("Invalid difference increment.")

        term_at = lambda index: increasing_difference_at(
            start,
            step,
            index,
            difference_increment,
        )

    else:
        raise ValueError("Unsupported number-sequence pattern.")

    expected_sequence = [
        term_at(index)
        for index in range(sequence_length)
    ]

    if sequence != expected_sequence:
        raise ValueError(
            "The sequence does not match its declared pattern."
        )

    return term_at(sequence_length)
