
from engine.matrix_generator import SHAPE_ORDER


def solve_matrix_question(question):
    """
    پاسخ ماتریس ۲×۲ را مستقل از correct_answer محاسبه می‌کند.

    قانون:
    شکل خانهٔ دوم هر ردیف، یک مرحله بعد از شکل اول
    در ترتیب SHAPE_ORDER است.
    """

    if question.get("rule_type") != "matrix":
        raise ValueError("Question is not a matrix question.")

    matrix = question.get("matrix")

    if (
        not isinstance(matrix, list)
        or len(matrix) != 2
        or any(not isinstance(row, list) or len(row) != 2 for row in matrix)
    ):
        raise ValueError("Matrix must be a 2x2 list.")

    top_left, top_right = matrix[0]
    bottom_left, bottom_right = matrix[1]

    if bottom_right is not None:
        raise ValueError("The bottom-right cell must be missing.")

    shape_count = len(SHAPE_ORDER)

    # بررسی اینکه شکل‌ها در فهرست معتبر باشند
    for shape in (top_left, top_right, bottom_left):
        if shape not in SHAPE_ORDER:
            raise ValueError(f"Unknown shape: {shape}")

    # هر دو ردیف باید یک گام جلو بروند
    top_left_index = SHAPE_ORDER.index(top_left)
    top_right_index = SHAPE_ORDER.index(top_right)
    bottom_left_index = SHAPE_ORDER.index(bottom_left)

    top_step = (top_right_index - top_left_index) % shape_count

    if top_step != 1:
        raise ValueError("The first row does not follow the matrix rule.")

    expected_bottom_left = SHAPE_ORDER[
        (top_left_index + 2) % shape_count
    ]

    if bottom_left != expected_bottom_left:
        raise ValueError("The second row does not follow the matrix rule.")

    answer_index = (bottom_left_index + top_step) % shape_count

    return SHAPE_ORDER[answer_index]
