
from engine.generator import (
    generate_rotation_question,
    generate_count_question,
    generate_number_question,
)

from engine.solver import (
    solve_rotation_question,
    solve_count_question,
    solve_number_question,
)

from engine.option_generator import generate_options

from engine.matrix_generator import generate_matrix_question
from engine.matrix_solver import solve_matrix_question
from engine.matrix_option_generator import generate_matrix_options

from engine.geometry_generator import generate_geometry_question
from engine.geometry_solver import solve_geometry_sequence
from engine.geometry_option_generator import generate_geometry_options

from engine.validator import validate_question


def test_rotation_pipeline():
    question = generate_rotation_question(seed=42)
    answer = solve_rotation_question(question)

    options = generate_options(
        question=question,
        correct_answer=answer,
        seed=42,
    )

    errors = validate_question(question, options, answer)

    assert answer == question["correct_answer"]
    assert len(options) == 4
    assert options.count(answer) == 1
    assert errors == []


def test_count_pipeline():
    question = generate_count_question(seed=42)
    answer = solve_count_question(question)

    options = generate_options(
        question=question,
        correct_answer=answer,
        seed=42,
    )

    errors = validate_question(question, options, answer)

    assert answer == question["correct_answer"]
    assert len(options) == 4
    assert options.count(answer) == 1
    assert errors == []


def test_number_pipeline():
    question = generate_number_question(seed=42)
    answer = solve_number_question(question)

    options = generate_options(
        question=question,
        correct_answer=answer,
        seed=42,
    )

    errors = validate_question(question, options, answer)

    assert answer == question["correct_answer"]
    assert len(options) == 4
    assert options.count(answer) == 1
    assert errors == []


def test_matrix_pipeline():
    question = generate_matrix_question(seed=42)
    answer = solve_matrix_question(question)

    options = generate_matrix_options(
        correct_answer=answer,
        seed=42,
    )

    errors = validate_question(question, options, answer)

    assert answer == question["correct_answer"]
    assert len(options) == 4
    assert options.count(answer) == 1
    assert errors == []


def test_geometry_pipeline():
    question = generate_geometry_question(
        difficulty="easy",
        seed=42,
    )

    result = solve_geometry_sequence(question["sequence"])

    assert result["success"] is True

    answer = result["answer"]

    generated_options = generate_geometry_options(
        correct_answer=answer,
        seed=42,
    )

    options = generated_options["options"]

    errors = validate_question(question, options, answer)

    assert answer == question["correct_answer"]
    assert len(options) == 4
    assert options.count(answer) == 1
    assert errors == []
