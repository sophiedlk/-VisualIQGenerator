
import random


def generate_rotation_options(question, correct_answer, seed=None):
    """
    Generate four unique answer options:
    one correct answer and three plausible distractors.
    """

    rng = random.Random(seed)

    sequence = question["sequence"]
    step_angle = question["parameters"]["step_angle"]
    last_angle = sequence[-1]

    correct_answer %= 360

    # Common mistakes made when solving rotation sequences.
    mistake_candidates = [
        # Reversing the direction of rotation.
        (last_angle - step_angle) % 360,

        # Repeating the last observed shape.
        last_angle % 360,

        # Applying the rotation step twice.
        (last_angle + 2 * step_angle) % 360,
    ]

    # Add backup options if any mistakes produce duplicate angles.
    backup_angles = [
        (correct_answer + offset) % 360
        for offset in [45, -45, 90, -90, 135, -135, 180]
    ]

    distractors = []

    for angle in mistake_candidates + backup_angles:
        angle %= 360

        if (
            angle != correct_answer
            and angle not in distractors
        ):
            distractors.append(angle)

    if len(distractors) < 3:
        raise ValueError(
            "Could not generate three unique distractors."
        )

    # Select the correct answer and three distinct distractors.
    options = [correct_answer] + distractors[:3]

    # Randomize the positions of the options.
    rng.shuffle(options)

    return options


def generate_count_options(question, correct_answer, seed=None):
    """ساخت چهار گزینه متفاوت برای سؤال‌های تغییر تعداد شکل‌ها."""

    rng = random.Random(seed)

    if type(correct_answer) is not int or not 1 <= correct_answer <= 6:
        raise ValueError(
            "Correct answer must be an integer from 1 to 6."
        )

    parameters = question.get("parameters", {})

    if not isinstance(parameters, dict):
        raise ValueError("Question parameters must be a dictionary.")

    step = parameters.get("step")

    if type(step) is not int or step == 0 or abs(step) >= 6:
        raise ValueError("Question must contain a valid count step.")

    # گزینه‌های اشتباه بر اساس خطاهای رایج در تشخیص الگو
    candidates = [
        (correct_answer - step - 1) % 6 + 1,
        (correct_answer + step - 1) % 6 + 1,
        (correct_answer + 1 - 1) % 6 + 1,
        (correct_answer - 2 - 1) % 6 + 1,
        (correct_answer + 2 - 1) % 6 + 1,
        1,
        2,
        3,
        4,
        5,
        6,
    ]

    distractors = []

    for candidate in candidates:
        if candidate != correct_answer and candidate not in distractors:
            distractors.append(candidate)

    if len(distractors) < 3:
        raise ValueError(
            "Could not generate three unique distractors."
        )

    selected_distractors = rng.sample(distractors, 3)
    options = [correct_answer] + selected_distractors
    rng.shuffle(options)

    return options


def generate_number_options(question, correct_answer, seed=None):
    """Generate four unique integer options for a number question."""
    import random

    if type(correct_answer) is not int or correct_answer < 1:
        raise ValueError("Correct answer must be a positive integer.")

    rng = random.Random(seed)
    parameters = question.get("parameters", {})

    if not isinstance(parameters, dict):
        raise ValueError("Question parameters must be a dictionary.")

    pattern = parameters.get("pattern")
    step = parameters.get("step")

    if type(step) is not int or step < 1:
        raise ValueError("Question must contain a valid positive step.")

    # Create plausible wrong answers based on the pattern.
    if pattern == "arithmetic":
        candidates = [
            correct_answer + step,
            correct_answer - step,
            correct_answer + 1,
            correct_answer - 1,
        ]

    elif pattern == "geometric":
        candidates = [
            correct_answer * step,
            correct_answer // step if step > 1 else correct_answer - 1,
            correct_answer + step,
            correct_answer - step,
        ]

    elif pattern == "increasing_difference":
        increment = parameters.get("difference_increment", 1)

        if type(increment) is not int or increment < 1:
            raise ValueError("Invalid difference increment.")

        candidates = [
            correct_answer + increment,
            correct_answer - increment,
            correct_answer + step,
            correct_answer - step,
        ]

    else:
        raise ValueError("Unsupported number-sequence pattern.")

    distractors = []

    for candidate in candidates:
        if (
            type(candidate) is int
            and candidate > 0
            and candidate != correct_answer
            and candidate not in distractors
        ):
            distractors.append(candidate)

    # Add nearby positive integers if the first candidates aren't enough.
    distance = 1

    while len(distractors) < 3:
        for candidate in (
            correct_answer - distance,
            correct_answer + distance,
        ):
            if (
                candidate > 0
                and candidate != correct_answer
                and candidate not in distractors
            ):
                distractors.append(candidate)

            if len(distractors) == 3:
                break

        distance += 1

    options = [correct_answer] + distractors[:3]
    rng.shuffle(options)

    return options
def generate_options(question, correct_answer, seed=None):
        """Generate options based on the question rule type."""

        if not isinstance(question, dict):
            raise ValueError("Question must be a dictionary.")

        rule_type = question.get("rule_type", "rotation")

        if rule_type == "rotation":
            return generate_rotation_options(
                question, correct_answer, seed
            )

        elif rule_type == "count":
            return generate_count_options(
                question, correct_answer, seed
            )

        elif rule_type == "number":
            return generate_number_options(
                question, correct_answer, seed
            )

        else:
            raise ValueError(
                f"Unsupported rule type: {rule_type}"
            )
