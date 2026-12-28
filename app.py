
import random
import secrets

from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for,
)

from engine.matrix_generator import generate_matrix_question
from engine.matrix_solver import solve_matrix_question
from engine.matrix_option_generator import generate_matrix_options

from engine.geometry_generator import generate_geometry_question
from engine.geometry_solver import solve_geometry_sequence
from engine.geometry_option_generator import generate_geometry_options

from engine.storage import save_question
from engine.generator import generate_question

from engine.solver import (
    solve_rotation_question,
    solve_count_question,
    solve_number_question,
)

from engine.option_generator import (
    generate_options,
    generate_count_options,
    generate_number_options,
)

from engine.validator import validate_question

from engine.results import (
    record_answer,
    get_student_stats,
    get_leaderboard,
)

from renderer.svg_renderer import (
    render_rotation_svg,
    render_count_svg,
    render_matrix_svg,
    render_shape_svg,
)

from renderer.geometry_renderer import render_geometry_svg


app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


DIFFICULTIES = {
    "easy": "آسان",
    "medium": "متوسط",
    "hard": "سخت",
}


def create_question(difficulty=None):
    """Generate, solve, validate, and save a new question."""

    if difficulty is None:
        difficulty = session.get("difficulty", "medium")

    if difficulty not in DIFFICULTIES:
        difficulty = "medium"

    rule_type = random.choice(
        ["rotation", "count", "number", "matrix", "geometry"]
    )

    if rule_type == "geometry":
        question = generate_geometry_question(
            difficulty=difficulty
        )

        result = solve_geometry_sequence(
            question["sequence"]
        )

        if not result.get("success"):
            raise ValueError(
                f"Geometry solver failed: {result}"
            )

        answer = result["answer"]

        geometry_options = generate_geometry_options(
            correct_answer=answer
        )

        options = geometry_options["options"]

    elif rule_type == "matrix":
        question = generate_matrix_question(
            difficulty=difficulty
        )

        answer = solve_matrix_question(question)

        options = generate_matrix_options(
            correct_answer=answer
        )

    elif rule_type == "number":
        question = generate_question(
            rule_type=rule_type,
            difficulty=difficulty,
        )

        answer = solve_number_question(question)

        options = generate_number_options(
            question=question,
            correct_answer=answer,
        )

    elif rule_type == "rotation":
        question = generate_question(
            rule_type=rule_type,
            difficulty=difficulty,
        )

        answer = solve_rotation_question(question)

        options = generate_options(
            question=question,
            correct_answer=answer,
        )

    else:
        question = generate_question(
            rule_type=rule_type,
            difficulty=difficulty,
        )

        answer = solve_count_question(question)

        options = generate_count_options(
            question=question,
            correct_answer=answer,
        )

    # Validate every question through the central validator.
    errors = validate_question(
        question=question,
        options=options,
        correct_answer=answer,
    )

    if errors:
        raise ValueError(
            f"Question validation failed ({rule_type}): {errors}"
        )

    # Save only validated questions.
    save_question(
        question=question,
        options=options,
        correct_answer=answer,
    )

    # Store the question in the student's session.
    session["sequence"] = question.get("sequence", [])
    session["matrix"] = question.get("matrix")
    session["answer"] = answer
    session["options"] = options
    session["parameters"] = question["parameters"]
    session["family"] = question["family"]
    session["rule_type"] = question["rule_type"]
    session["difficulty"] = difficulty
    session["prompt"] = question["prompt"]
    session["explanation"] = question["explanation"]
    session["answered"] = False

    return question, options


@app.route("/start", methods=["GET", "POST"])
def start():
    """Ask for the student's name before starting the quiz."""

    if request.method == "GET":
        if session.get("student_name"):
            return redirect(url_for("index"))

        return render_template("start.html")

    student_name = request.form.get(
        "student_name", ""
    ).strip()

    if not student_name:
        return render_template(
            "start.html",
            error="لطفاً نام خود را وارد کن.",
        )

    if len(student_name) > 60:
        return render_template(
            "start.html",
            error="نام نباید بیشتر از ۶۰ نویسه باشد.",
            student_name=student_name,
        )

    session["student_name"] = student_name

    for key in (
        "answer",
        "sequence",
        "matrix",
        "options",
        "parameters",
        "family",
        "rule_type",
        "answered",
        "prompt",
        "explanation",
    ):
        session.pop(key, None)

    create_question(
        session.get("difficulty", "medium")
    )

    return redirect(url_for("index"))


def render_current_question(
    feedback=None,
    selected_option=None,
):
    """Prepare the current question and its SVG images."""

    if "answer" not in session:
        create_question(
            session.get("difficulty", "medium")
        )

    rule_type = session["rule_type"]

    question = {
        "family": session["family"],
        "rule_type": rule_type,
        "sequence": session.get("sequence", []),
        "matrix": session.get("matrix"),
        "parameters": session["parameters"],
        "difficulty": session["difficulty"],
        "prompt": session["prompt"],
        "explanation": session["explanation"],
    }

    stored_options = session["options"]

    options = stored_options
    sequence_svgs = []
    option_svgs = {}
    matrix_svg = None

    if rule_type == "number":
        pass

    elif rule_type == "matrix":
        matrix_svg = render_matrix_svg(
            question["matrix"]
        )

        option_svgs = {
            option: render_shape_svg(option)
            for option in stored_options
        }

    elif rule_type == "rotation":
        sequence_svgs = [
            render_rotation_svg(angle)
            for angle in question["sequence"]
        ]

        option_svgs = {
            option: render_rotation_svg(option)
            for option in stored_options
        }

    elif rule_type == "geometry":
        sequence_svgs = [
            render_geometry_svg(
                diagonal=state["diagonal"],
                vertical=state["vertical"],
                horizontal=state["horizontal"],
            )
            for state in question["sequence"]
        ]

        # Use numeric option IDs in the HTML form.
        options = list(range(len(stored_options)))

        option_svgs = {
            index: render_geometry_svg(
                diagonal=state["diagonal"],
                vertical=state["vertical"],
                horizontal=state["horizontal"],
            )
            for index, state in enumerate(stored_options)
        }

    else:  # count
        sequence_svgs = [
            render_count_svg(
                count,
                shape="circle",
                size=140,
            )
            for count in question["sequence"]
        ]

        option_svgs = {
            option: render_count_svg(
                option,
                shape="circle",
                size=140,
            )
            for option in stored_options
        }

    student_stats = get_student_stats(
        session["student_name"]
    )

    return render_template(
        "index.html",
        question=question,
        options=options,
        feedback=feedback,
        selected_option=selected_option,
        sequence_svgs=sequence_svgs,
        option_svgs=option_svgs,
        matrix_svg=matrix_svg,
        difficulties=DIFFICULTIES,
        student_stats=student_stats,
    )


@app.route("/", methods=["GET", "POST"])
def index():
    """Display a question and record the student's answer."""

    if not session.get("student_name"):
        return redirect(url_for("start"))

    if (
        request.method == "POST"
        and request.form.get("action") == "check"
    ):
        if "answer" not in session:
            create_question(
                session.get("difficulty", "medium")
            )

            return render_current_question(
                feedback="یک سؤال جدید ساخته شد. لطفاً پاسخ بده."
            )

        selected_option = request.form.get("option")

        if selected_option is None:
            return render_current_question(
                feedback="لطفاً یکی از گزینه‌ها را انتخاب کن."
            )

        rule_type = session["rule_type"]
        stored_options = session["options"]

        if rule_type == "matrix":
            selected_answer = selected_option

        elif rule_type == "geometry":
            try:
                option_index = int(selected_option)
            except (TypeError, ValueError):
                return render_current_question(
                    feedback="گزینهٔ انتخاب‌شده معتبر نیست."
                )

            if not 0 <= option_index < len(stored_options):
                return render_current_question(
                    feedback="این گزینه متعلق به سؤال فعلی نیست."
                )

            selected_answer = stored_options[option_index]
            selected_option = option_index

        else:
            try:
                selected_answer = int(selected_option)
            except (TypeError, ValueError):
                return render_current_question(
                    feedback="گزینهٔ انتخاب‌شده معتبر نیست."
                )

        if selected_answer not in stored_options:
            return render_current_question(
                feedback="این گزینه متعلق به سؤال فعلی نیست."
            )

        if session.get("answered", False):
            return render_current_question(
                feedback=(
                    "پاسخ این سؤال قبلاً ثبت شده است. "
                    "برای ادامه، سؤال جدید بساز."
                ),
                selected_option=selected_option,
            )

        correct_answer = session["answer"]

        question_for_result = {
            "difficulty": session["difficulty"],
            "family": session["family"],
            "rule_type": rule_type,
            "sequence": session.get("sequence", []),
        }

        if rule_type == "matrix":
            question_for_result["matrix"] = session["matrix"]

        record_answer(
            student_name=session["student_name"],
            question=question_for_result,
            selected_answer=selected_answer,
            correct_answer=correct_answer,
        )

        session["answered"] = True

        if selected_answer == correct_answer:
            feedback = "آفرین! پاسخ درست است و نتیجه ثبت شد."
        else:
            feedback = "پاسخ درست نیست؛ نتیجه ثبت شد."

        return render_current_question(
            feedback=feedback,
            selected_option=selected_option,
        )

    return render_current_question()


@app.route("/new", methods=["POST"])
def new_question():
    """Generate a new question at the selected difficulty."""

    if not session.get("student_name"):
        return redirect(url_for("start"))

    difficulty = request.form.get(
        "difficulty",
        session.get("difficulty", "medium"),
    )

    if difficulty not in DIFFICULTIES:
        difficulty = "medium"

    create_question(difficulty)

    return redirect(url_for("index"))


@app.route("/logout", methods=["POST"])
def logout():
    """End the current student's session."""

    session.clear()
    return redirect(url_for("start"))


@app.route("/leaderboard")
def leaderboard():
    """Display the student ranking table."""

    if not session.get("student_name"):
        return redirect(url_for("start"))

    students = get_leaderboard(min_answers=10)

    return render_template(
        "leaderboard.html",
        students=students,
    )


if __name__ == "__main__":
    app.run(debug=True)
