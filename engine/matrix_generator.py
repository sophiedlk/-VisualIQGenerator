
import random


SHAPE_ORDER = [
    "triangle",
    "circle",
    "square",
    "diamond",
    "star",
    "hexagon",
]


def generate_matrix_question(difficulty="easy", seed=None):
    """
    تولید سؤال ماتریس تصویری ۲×۲.

    قانون:
    در هر ردیف، شکل دوم یک مرحله بعد از شکل اول
    در فهرست SHAPE_ORDER قرار دارد.
    """

    if difficulty not in ("easy", "medium", "hard"):
        raise ValueError(
            f"Unsupported difficulty: {difficulty}"
        )

    rng = random.Random(seed)

    # شروع متفاوت بر اساس سطح دشواری
    if difficulty == "easy":
        start_index = rng.randint(0, 2)
    elif difficulty == "medium":
        start_index = rng.randint(1, 3)
    else:
        start_index = rng.randint(0, 4)

    # سه خانهٔ معلوم ماتریس
    top_left = SHAPE_ORDER[start_index]
    top_right = SHAPE_ORDER[(start_index + 1) % len(SHAPE_ORDER)]
    bottom_left = SHAPE_ORDER[(start_index + 2) % len(SHAPE_ORDER)]

    # پاسخ: شکل بعدی در همان ترتیب
    correct_answer = SHAPE_ORDER[
        (start_index + 3) % len(SHAPE_ORDER)
    ]

    return {
        "family": "visual_matrix",
        "rule_type": "matrix",
        "difficulty": difficulty,
        "matrix": [
            [top_left, top_right],
            [bottom_left, None],
        ],
        "correct_answer": correct_answer,
        "parameters": {
            "start_index": start_index,
            "step": 1,
            "shape_order": SHAPE_ORDER.copy(),
        },
        "prompt": "کدام شکل باید جای علامت سؤال قرار بگیرد؟",
        "explanation": (
            "در هر ردیف، شکل دوم یک مرحله بعد از شکل اول "
            "در ترتیب مشخص‌شده قرار دارد."
        ),
    }
