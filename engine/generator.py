
"""تولید سؤال‌های هوش تصویری بر اساس قواعد پارامتری."""

import random


from engine.rules import (
    RotationRule,
    count_at,
    arithmetic_at,
    geometric_at,
    increasing_difference_at,
)


DIFFICULTY_SETTINGS = {
    "easy": {
        "start_angles": [0, 90, 180, 270],
        "step_angles": [90, 180],
        "sequence_lengths": [3],
    },
    "medium": {
        "start_angles": list(range(0, 360, 45)),
        "step_angles": [45, 90, 135],
        "sequence_lengths": [4],
    },
    "hard": {
        "start_angles": list(range(0, 360, 45)),
        "step_angles": [45, 90, 135, 180, 225, 270, 315],
        "sequence_lengths": [4, 5],
    },
}

COUNT_DIFFICULTY_SETTINGS = {
    "easy": {
        "starts": [1, 2, 3],
        "steps": [1],
        "lengths": [3],
    },
    "medium": {
        "starts": [1, 2, 3, 4],
        "steps": [1, 2, -1],
        "lengths": [4],
    },
    "hard": {
        "starts": [1, 2, 3, 4, 5, 6],
        "steps": [1, 2, 3, -1, -2],
        "lengths": [4, 5],
    },
}


def generate_rotation_question(
    start_angle=None,
    step_angle=None,
    sequence_length=None,
    difficulty="medium",
    seed=None,
):
    """یک سؤال دنباله‌ای بر اساس چرخش شکل تولید می‌کند."""

    if difficulty not in DIFFICULTY_SETTINGS:
        raise ValueError(
            "Difficulty must be easy, medium, or hard."
        )

    rng = random.Random(seed)
    settings = DIFFICULTY_SETTINGS[difficulty]

    if start_angle is None:
        start_angle = rng.choice(settings["start_angles"])
    elif type(start_angle) is not int:
        raise ValueError("Start angle must be an integer.")
    else:
        start_angle %= 360

    if step_angle is None:
        step_angle = rng.choice(settings["step_angles"])
    elif type(step_angle) is not int:
        raise ValueError("Step angle must be an integer.")
    else:
        step_angle %= 360

    if sequence_length is None:
        sequence_length = rng.choice(
            settings["sequence_lengths"]
        )

    if (
        type(sequence_length) is not int
        or sequence_length < 2
    ):
        raise ValueError(
            "Sequence length must be an integer of at least 2."
        )

    rule = RotationRule(start_angle, step_angle)

    sequence = [
        rule.angle_at(index)
        for index in range(sequence_length)
    ]

    correct_answer = rule.angle_at(sequence_length)

    return {
        "family": "shape_sequence",
        "rule_type": "rotation",
        "difficulty": difficulty,
        "sequence": sequence,
        "missing_step": sequence_length,
        "parameters": {
            "start_angle": start_angle,
            "step_angle": step_angle,
            "sequence_length": sequence_length,
        },
        "correct_answer": correct_answer,
        "prompt": (
            "الگوی چرخش شکل‌ها را پیدا کن و شکل بعدی را مشخص کن."
        ),
        "explanation": (
            f"زاویه در هر مرحله {step_angle} درجه تغییر می‌کند. "
            f"پس زاویه شکل بعدی {correct_answer} درجه است."
        ),
    }


def generate_count_question(
    start_count=None,
    step=None,
    sequence_length=None,
    difficulty="medium",
    seed=None,
):
    """سؤال الگوی افزایش یا کاهش تعداد شکل‌ها را تولید می‌کند."""

    if difficulty not in COUNT_DIFFICULTY_SETTINGS:
        raise ValueError(
            "Difficulty must be easy, medium, or hard."
        )

    rng = random.Random(seed)
    config = COUNT_DIFFICULTY_SETTINGS[difficulty]

    if start_count is None:
        start_count = rng.choice(config["starts"])

    if step is None:
        step = rng.choice(config["steps"])

    if sequence_length is None:
        sequence_length = rng.choice(config["lengths"])

    if (
        type(start_count) is not int
        or not 1 <= start_count <= 6
    ):
        raise ValueError(
            "start_count must be an integer from 1 to 6."
        )

    if (
        type(step) is not int
        or step == 0
        or abs(step) >= 6
    ):
        raise ValueError(
            "step must be a non-zero integer between -5 and 5."
        )

    if (
        type(sequence_length) is not int
        or sequence_length < 2
    ):
        raise ValueError(
            "sequence_length must be an integer of at least 2."
        )

    sequence = [
        count_at(start_count, step, index)
        for index in range(sequence_length)
    ]

    correct_answer = count_at(
        start_count,
        step,
        sequence_length,
    )

    return {
        "family": "changing_count",
        "rule_type": "count",
        "difficulty": difficulty,
        "sequence": sequence,
        "missing_step": sequence_length,
        "parameters": {
            "start_count": start_count,
            "step": step,
            "sequence_length": sequence_length,
            "maximum": 6,
        },
        "correct_answer": correct_answer,
        "prompt": (
            "به تغییر تعداد شکل‌ها دقت کن و تعداد مرحله بعد را پیدا کن."
        ),
        "explanation": (
            f"تعداد شکل‌ها در هر مرحله {step} واحد تغییر می‌کند. "
            f"تعداد مرحله بعد {correct_answer} است."
        ),
    }



def generate_question(rule_type="rotation", **kwargs):
    """بر اساس نوع قانون، سؤال مناسب را تولید می‌کند."""

    generators = {
        "rotation": generate_rotation_question,
        "count": generate_count_question,
        "number": generate_number_question,
    }

    if rule_type not in generators:
        raise ValueError(
            f"Unsupported rule type: {rule_type}"
        )

    return generators[rule_type](**kwargs)


NUMBER_DIFFICULTY_SETTINGS = {
    "easy": {
        "patterns": ["arithmetic"],
        "starts": [1, 2, 3, 4, 5],
        "steps": [2, 3, 4],
        "lengths": [3, 4],
    },
    "medium": {
        "patterns": ["arithmetic", "geometric"],
        "starts": [2, 3, 4, 5],
        "steps": [2, 3, 4],
        "lengths": [4],
    },
    "hard": {
        "patterns": ["arithmetic", "geometric", "increasing_difference"],
        "starts": [1, 2, 3, 4],
        "steps": [2, 3, 4],
        "lengths": [4, 5],
    },
}


def generate_number_question(
    pattern=None,
    start=None,
    step=None,
    sequence_length=None,
    difference_increment=None,
    difficulty="medium",
    seed=None,
):
    """Generate a number-sequence question from a mathematical rule."""

    if difficulty not in NUMBER_DIFFICULTY_SETTINGS:
        raise ValueError("Invalid difficulty level.")

    rng = random.Random(seed)
    settings = NUMBER_DIFFICULTY_SETTINGS[difficulty]

    if pattern is None:
        pattern = rng.choice(settings["patterns"])

    if pattern not in settings["patterns"]:
        raise ValueError(
            "This pattern is not allowed at the selected difficulty."
        )

    if start is None:
        start = rng.choice(settings["starts"])

    if type(start) is not int or start < 1:
        raise ValueError("Start must be a positive integer.")

    if step is None:
        step = rng.choice(settings["steps"])

    if type(step) is not int or step < 1:
        raise ValueError("Step must be a positive integer.")

    if sequence_length is None:
        sequence_length = rng.choice(settings["lengths"])

    if (
        type(sequence_length) is not int
        or sequence_length < 3
        or sequence_length > 6
    ):
        raise ValueError("Sequence length must be from 3 to 6.")

    if pattern == "increasing_difference":
        if difference_increment is None:
            difference_increment = 2

        if (
            type(difference_increment) is not int
            or difference_increment < 1
        ):
            raise ValueError(
                "Difference increment must be a positive integer."
            )

    def term_at(index):
        if pattern == "arithmetic":
            return arithmetic_at(start, step, index)

        if pattern == "geometric":
            return geometric_at(start, step, index)

        return increasing_difference_at(
            start,
            step,
            index,
            difference_increment,
        )

    sequence = [
        term_at(index)
        for index in range(sequence_length)
    ]
    answer = term_at(sequence_length)

    pattern_names = {
        "arithmetic": "حسابی",
        "geometric": "ضربی",
        "increasing_difference": "تفاضل افزایشی",
    }

    sequence_text = "، ".join(map(str, sequence))

    return {
        "family": "number_sequence",
        "rule_type": "number",
        "difficulty": difficulty,
        "sequence": sequence,
        "missing_step": sequence_length,
        "parameters": {
            "pattern": pattern,
            "start": start,
            "step": step,
            "sequence_length": sequence_length,
            "difference_increment": difference_increment,
        },
        "correct_answer": answer,
        "prompt": f"الگوی عددی زیر را بررسی کنید: {sequence_text}، ؟",
        "explanation": (
            f"نوع الگو: {pattern_names[pattern]}. "
            f"عدد بعدی در این الگو {answer} است."
        ),
    }
