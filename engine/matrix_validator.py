
from engine.matrix_generator import SHAPE_ORDER
from engine.matrix_solver import solve_matrix_question


def validate_matrix_question(question, options):
    """
    اعتبارسنجی سؤال ماتریس تصویری و گزینه‌های آن.

    در صورت معتبر بودن، فهرست خطاها خالی است.
    """

    errors = []

    if not isinstance(question, dict):
        return ["Question must be a dictionary."]

    if question.get("family") != "visual_matrix":
        errors.append("Invalid question family.")

    if question.get("rule_type") != "matrix":
        errors.append("Invalid rule type.")

    if question.get("difficulty") not in ("easy", "medium", "hard"):
        errors.append("Invalid difficulty.")

    matrix = question.get("matrix")

    if (
        not isinstance(matrix, list)
        or len(matrix) != 2
        or any(not isinstance(row, list) or len(row) != 2 for row in matrix)
    ):
        errors.append("Matrix must be a 2x2 list.")
        return errors

    if matrix[1][1] is not None:
        errors.append("The bottom-right cell must be missing.")

    visible_shapes = [
        matrix[0][0],
        matrix[0][1],
        matrix[1][0],
    ]

    if any(shape not in SHAPE_ORDER for shape in visible_shapes):
        errors.append("Matrix contains an unknown shape.")
    else:
        try:
            solved_answer = solve_matrix_question(question)

            if question.get("correct_answer") != solved_answer:
                errors.append("Stored answer does not match solver answer.")

        except (ValueError, TypeError, IndexError):
            errors.append("Matrix does not follow the expected rule.")

    if not isinstance(options, list):
        errors.append("Options must be a list.")
        return errors

    if len(options) != 4:
        errors.append("There must be exactly four options.")

    if any(
        not isinstance(option, str) or option not in SHAPE_ORDER
        for option in options
    ):
        errors.append("Options contain an unknown shape.")

    if all(isinstance(option, str) for option in options):
        if len(set(options)) != len(options):
            errors.append("Options must be unique.")

    correct_answer = question.get("correct_answer")

    if options.count(correct_answer) != 1:
        errors.append("Correct answer must appear exactly once.")

    return errors
