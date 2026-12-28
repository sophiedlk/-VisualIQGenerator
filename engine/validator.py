
from engine.solver import solve_rotation_question
from engine.solver import solve_number_question
from engine.matrix_validator import validate_matrix_question
from engine.geometry_validator import validate_geometry_question

def validate_rotation_question(question, options, correct_answer):
    errors = []

    # Check that the question is a dictionary.
    if not isinstance(question, dict):
        return ["The question must be a dictionary."]

    # Check that the sequence exists and is a list.
    sequence = question.get("sequence")

    if not isinstance(sequence, list):
        return ["The question sequence must be a list."]

    # At least two observed shapes are required.
    if len(sequence) < 2:
        errors.append(
            "The sequence must contain at least two observed angles."
        )

    # Every observed angle must be an integer from 0 to 359.
    if any(
        type(angle) is not int or not 0 <= angle < 360
        for angle in sequence
    ):
        errors.append(
            "Sequence angles must be integers from 0 to 359."
        )

    # Check the options container before using it.
    if not isinstance(options, list):
        return errors + ["Options must be provided as a list."]

    # There must be exactly four options.
    if len(options) != 4:
        errors.append(
            "The question must have exactly four options."
        )

    # All options must be different.
    try:
        if len(set(options)) != len(options):
            errors.append("Duplicate options were found.")
    except TypeError:
        errors.append("Options must contain valid angle values.")
        return errors

    # Every option must be an integer angle from 0 to 359.
    if any(
        type(angle) is not int or not 0 <= angle < 360
        for angle in options
    ):
        errors.append(
            "Options must be integer angles from 0 to 359."
        )

    # Check that the question's metadata is consistent.
    parameters = question.get("parameters")

    if not isinstance(parameters, dict):
        errors.append("Question parameters must be a dictionary.")
        return errors

    step_angle = parameters.get("step_angle")

    if type(step_angle) is not int or not 0 <= step_angle < 360:
        errors.append(
            "The rotation step must be an integer from 0 to 359."
        )
        return errors

    # Verify the observed sequence follows the declared rotation rule.
    if (
        len(sequence) >= 2
        and all(
            type(angle) is int and 0 <= angle < 360
            for angle in sequence
        )
    ):
        for index in range(len(sequence) - 1):
            expected_next = (
                sequence[index] + step_angle
            ) % 360

            if sequence[index + 1] != expected_next:
                errors.append(
                    "The sequence does not follow its declared "
                    "rotation step."
                )
                break

    # Independently calculate the answer.
    try:
        solved_answer = solve_rotation_question(question)

        if correct_answer != solved_answer:
            errors.append("The supplied answer is incorrect.")

        if (
            isinstance(options, list)
            and options.count(solved_answer) != 1
        ):
            errors.append(
                "The correct answer must appear exactly once."
            )

    except (KeyError, TypeError, ValueError) as error:
        errors.append(
            f"Question could not be solved: {error}"
        )

    return errors


def validate_count_question(question, options, correct_answer):
    """اعتبارسنجی سؤال‌های تغییر تعداد شکل‌ها."""

    errors = []

    if not isinstance(question, dict):
        return ["Question must be a dictionary."]

    sequence = question.get("sequence")

    if not isinstance(sequence, list) or len(sequence) < 2:
        return ["Sequence must contain at least two count values."]

    if any(
        type(value) is not int or not 1 <= value <= 6
        for value in sequence
    ):
        errors.append("Sequence values must be integers from 1 to 6.")

    parameters = question.get("parameters")

    if not isinstance(parameters, dict):
        return errors + ["Question parameters must be a dictionary."]

    start_count = parameters.get("start_count")
    step = parameters.get("step")
    sequence_length = parameters.get("sequence_length")
    maximum = parameters.get("maximum", 6)

    if type(start_count) is not int or not 1 <= start_count <= 6:
        errors.append("start_count must be an integer from 1 to 6.")

    if type(step) is not int or step == 0 or abs(step) >= 6:
        errors.append("step must be a non-zero integer between -5 and 5.")

    if (
        type(sequence_length) is not int
        or sequence_length != len(sequence)
    ):
        errors.append("sequence_length must match the sequence length.")

    if type(maximum) is not int or maximum != 6:
        errors.append("maximum must be 6.")

    if errors:
        return errors

    expected_sequence = [
        ((start_count - 1 + step * index) % maximum) + 1
        for index in range(sequence_length)
    ]

    if sequence != expected_sequence:
        errors.append("Sequence does not match its declared count rule.")

    expected_answer = (
        (start_count - 1 + step * sequence_length) % maximum
    ) + 1

    if type(correct_answer) is not int or correct_answer != expected_answer:
        errors.append("The supplied answer is incorrect.")

    if not isinstance(options, list):
        return errors + ["Options must be provided as a list."]

    if len(options) != 4:
        errors.append("The question must have exactly four options.")

    try:
        if len(set(options)) != len(options):
            errors.append("Duplicate options were found.")
    except TypeError:
        return errors + ["Options must contain valid count values."]

    if any(
        type(option) is not int or not 1 <= option <= 6
        for option in options
    ):
        errors.append("Options must be integers from 1 to 6.")

    if isinstance(options, list) and options.count(expected_answer) != 1:
        errors.append("The correct answer must appear exactly once.")

    return errors


def validate_number_question(question, options, correct_answer):
    """Validate a generated number-sequence question."""

    errors = []

    if not isinstance(question, dict):
        return ["Question must be a dictionary."]

    if question.get("family") != "number_sequence":
        errors.append("Invalid question family.")

    if question.get("rule_type") != "number":
        errors.append("Invalid question rule type.")

    if question.get("difficulty") not in {"easy", "medium", "hard"}:
        errors.append("Invalid difficulty level.")

    sequence = question.get("sequence")

    if (
        not isinstance(sequence, list)
        or len(sequence) < 3
        or any(type(value) is not int or value < 1 for value in sequence)
    ):
        errors.append("Sequence must contain at least three positive integers.")

    if not isinstance(options, list) or len(options) != 4:
        errors.append("Exactly four options are required.")
    elif (
        any(type(option) is not int or option < 1 for option in options)
        or len(set(options)) != 4
    ):
        errors.append("Options must be four distinct positive integers.")

    if type(correct_answer) is not int or correct_answer < 1:
        errors.append("Correct answer must be a positive integer.")
    elif isinstance(options, list) and options.count(correct_answer) != 1:
        errors.append("Correct answer must appear exactly once in options.")

    if not errors:
        try:
            solved_answer = solve_number_question(question)

            if solved_answer != correct_answer:
                errors.append("Correct answer does not match the solver.")
        except (ValueError, TypeError, KeyError, IndexError):
            errors.append("Question could not be solved or has invalid parameters.")

    return errors




def validate_question(question, options, correct_answer):
    """Route a question to its appropriate validator."""

    if not isinstance(question, dict):
        return ["Question must be a dictionary."]

    rule_type = question.get("rule_type")

    if rule_type in {"rotation", "count", "number"}:
        if rule_type == "rotation":
            return validate_rotation_question(
                question, options, correct_answer
            )

        if rule_type == "count":
            return validate_count_question(
                question, options, correct_answer
            )

        return validate_number_question(
            question, options, correct_answer
        )

    if rule_type == "matrix":
        # Work on a copy so the original question is not modified.
        question_for_validation = question.copy()
        question_for_validation["correct_answer"] = correct_answer

        return validate_matrix_question(
            question_for_validation,
            options,
        )

    if rule_type == "geometry":
        if not isinstance(options, list):
            return ["Options must be a list."]

        # Find the correct option.
        matching_indices = [
            index
            for index, option in enumerate(options)
            if option == correct_answer
        ]

        if len(matching_indices) != 1:
            return [
                "The correct answer must appear exactly once in options."
            ]

        # Geometry validator expects the answer inside the question.
        question_for_validation = question.copy()
        question_for_validation["correct_answer"] = correct_answer

        options_result = {
            "options": options,
            "correct_index": matching_indices[0],
        }

        return validate_geometry_question(
            question_for_validation,
            options_result,
        )

    return [f"Unsupported question rule type: {rule_type}"]
