
import random

from engine.matrix_generator import SHAPE_ORDER


def generate_matrix_options(correct_answer, seed=None):
    """
    تولید چهار گزینهٔ متفاوت برای سؤال ماتریس تصویری.
    پاسخ صحیح دقیقاً یک بار در گزینه‌ها قرار می‌گیرد.
    """

    if correct_answer not in SHAPE_ORDER:
        raise ValueError("Unknown correct answer.")

    rng = random.Random(seed)

    # سه گزینهٔ اشتباه را از شکل‌های دیگر انتخاب می‌کنیم.
    wrong_answers = [
        shape
        for shape in SHAPE_ORDER
        if shape != correct_answer
    ]

    distractors = rng.sample(wrong_answers, 3)

    options = distractors + [correct_answer]
    rng.shuffle(options)

    return options
