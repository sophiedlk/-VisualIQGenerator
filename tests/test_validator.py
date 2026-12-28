
from engine.generator import generate_rotation_question
from engine.solver import solve_rotation_question
from engine.option_generator import generate_options
from engine.validator import validate_rotation_question
import engine.validator as validator

def test_valid_question():
    question = generate_rotation_question()

    answer = solve_rotation_question(question)

    options = generate_options(
        question=question,
        correct_answer=answer
    )

    errors = validate_rotation_question(
        question=question,
        options=options,
        correct_answer=answer
    )

    assert errors == [], f"Validation errors: {errors}"
    assert len(options) == 4
    assert len(set(options)) == 4
    assert options.count(answer) == 1


def test_duplicate_options_are_rejected():
    question = generate_rotation_question()
    answer = solve_rotation_question(question)

    options = [answer, 90, 90, 180]

    errors = validate_rotation_question(
        question=question,
        options=options,
        correct_answer=answer
    )

    assert any(
        "Duplicate" in error
        for error in errors
    )


def test_random_questions():
    """Generate and validate 500 random questions."""

    for index in range(500):
        question = generate_rotation_question()

        answer = solve_rotation_question(question)

        options = generate_options(
            question=question,
            correct_answer=answer
        )

        errors = validate_rotation_question(
            question=question,
            options=options,
            correct_answer=answer
        )

        assert errors == [], (
            f"Question {index + 1} failed: {errors}"
        )

        assert len(options) == 4, (
            f"Question {index + 1} does not have four options."
        )

        assert len(set(options)) == 4, (
            f"Question {index + 1} has duplicate options."
        )

        assert options.count(answer) == 1, (
            f"Question {index + 1} has an incorrect answer set."
        )

    print("500 random questions passed all checks!")


if __name__ == "__main__":
    test_valid_question()
    test_duplicate_options_are_rejected()
    test_random_questions()

    print("All validator tests passed!")


from engine.option_generator import generate_options


def test_options_are_four_unique_angles():
    question = {
        "sequence": [0, 90, 180],
        "parameters": {
            "start_angle": 0,
            "step_angle": 90,
            "sequence_length": 3
        }
    }

    correct_answer = 270

    options = generate_options(
        question=question,
        correct_answer=correct_answer,
        seed=42
    )

    assert len(options) == 4
    assert len(set(options)) == 4
    assert correct_answer in options
    assert all(
        isinstance(angle, int) and 0 <= angle < 360
        for angle in options
    )

def test_rejects_inconsistent_rotation_sequence():
    question = {
        "family": "shape_sequence",
        "rule_type": "rotation",
        "difficulty": "easy",
        "sequence": [0, 90, 270],
        "missing_step": 3,
        "parameters": {
            "start_angle": 0,
            "step_angle": 90,
            "sequence_length": 3
        }
    }

    options = [0, 90, 180, 270]

    errors = validate_rotation_question(
        question=question,
        options=options,
        correct_answer=0
    )

    assert any(
        "does not follow" in error
        for error in errors
    )


def test_rejects_invalid_sequence_angle():
    question = {
        "family": "shape_sequence",
        "rule_type": "rotation",
        "difficulty": "easy",
        "sequence": [0, 90, 400],
        "missing_step": 3,
        "parameters": {
            "start_angle": 0,
            "step_angle": 90,
            "sequence_length": 3
        }
    }

    options = [0, 90, 180, 270]

    errors = validate_rotation_question(
        question=question,
        options=options,
        correct_answer=180
    )

    assert any(
        "Sequence angles" in error
        for error in errors
    )


def test_rejects_invalid_rotation_step():
    question = {
        "family": "shape_sequence",
        "rule_type": "rotation",
        "difficulty": "easy",
        "sequence": [0, 90, 180],
        "missing_step": 3,
        "parameters": {
            "start_angle": 0,
            "step_angle": 400,
            "sequence_length": 3
        }
    }

    options = [0, 90, 180, 270]

    errors = validate_rotation_question(
        question=question,
        options=options,
        correct_answer=270
    )

    assert any(
        "rotation step" in error
        for error in errors
    )

def test_central_validator_routes_rotation(monkeypatch):
    def fake_validator(question, options, correct_answer):
        return []

    monkeypatch.setattr(
        validator,
        "validate_rotation_question",
        fake_validator
    )

    errors = validator.validate_question(
        {"rule_type": "rotation"},
        [0, 90, 180, 270],
        180
    )

    assert errors == []


def test_central_validator_routes_count(monkeypatch):
    def fake_validator(question, options, correct_answer):
        return []

    monkeypatch.setattr(
        validator,
        "validate_count_question",
        fake_validator
    )

    errors = validator.validate_question(
        {"rule_type": "count"},
        [1, 2, 3, 4],
        3
    )

    assert errors == []


def test_central_validator_routes_number(monkeypatch):
    def fake_validator(question, options, correct_answer):
        return []

    monkeypatch.setattr(
        validator,
        "validate_number_question",
        fake_validator
    )

    errors = validator.validate_question(
        {"rule_type": "number"},
        [2, 4, 6, 8],
        8
    )

    assert errors == []


def test_central_validator_routes_matrix(monkeypatch):
    def fake_validator(question, options):
        assert question["correct_answer"] == "circle"
        assert options == ["circle", "square", "star", "diamond"]
        return []

    monkeypatch.setattr(
        validator,
        "validate_matrix_question",
        fake_validator
    )

    question = {"rule_type": "matrix"}

    errors = validator.validate_question(
        question,
        ["circle", "square", "star", "diamond"],
        "circle"
    )

    assert errors == []
    assert "correct_answer" not in question


def test_central_validator_routes_geometry(monkeypatch):
    def fake_validator(question, options_result):
        assert question["correct_answer"] == {"vertical": True}
        assert options_result["correct_index"] == 1
        assert len(options_result["options"]) == 4
        return []

    monkeypatch.setattr(
        validator,
        "validate_geometry_question",
        fake_validator
    )

    correct_answer = {"vertical": True}
    options = [
        {"vertical": False},
        correct_answer,
        {"horizontal": True},
        {"diagonal": "ascending"}
    ]

    question = {"rule_type": "geometry"}

    errors = validator.validate_question(
        question,
        options,
        correct_answer
    )

    assert errors == []
    assert "correct_answer" not in question


def test_central_validator_rejects_non_dictionary():
    errors = validator.validate_question(
        [],
        [],
        None
    )

    assert errors == ["Question must be a dictionary."]


def test_central_validator_rejects_unknown_rule_type():
    errors = validator.validate_question(
        {"rule_type": "unknown"},
        [],
        None
    )

    assert errors == ["Unsupported question rule type: unknown"]


# Additional rotation validator edge-case tests

def make_valid_rotation_case():
    question = generate_rotation_question()
    answer = solve_rotation_question(question)
    options = generate_options(
        question=question,
        correct_answer=answer
    )
    return question, options, answer


def test_rotation_validator_rejects_non_dictionary():
    assert validate_rotation_question([], [], None) == [
        "The question must be a dictionary."
    ]


def test_rotation_validator_rejects_non_list_sequence():
    question, options, answer = make_valid_rotation_case()
    question["sequence"] = "invalid"

    errors = validate_rotation_question(question, options, answer)

    assert any("sequence must be a list" in e.lower() for e in errors)


def test_rotation_validator_rejects_short_sequence():
    question, options, answer = make_valid_rotation_case()
    question["sequence"] = [0]

    errors = validate_rotation_question(question, options, answer)

    assert any("at least two" in e for e in errors)


def test_rotation_validator_rejects_non_list_options():
    question, _, answer = make_valid_rotation_case()

    errors = validate_rotation_question(question, None, answer)

    assert any("list" in e.lower() for e in errors)


def test_rotation_validator_rejects_wrong_option_count():
    question, _, answer = make_valid_rotation_case()

    errors = validate_rotation_question(
        question, [answer, 90, 180], answer
    )

    assert any("exactly four" in e for e in errors)


def test_rotation_validator_rejects_unhashable_options():
    question, _, answer = make_valid_rotation_case()

    errors = validate_rotation_question(
        question, [[answer], 90, 180, 270], answer
    )

    assert any("valid angle values" in e for e in errors)


def test_rotation_validator_rejects_invalid_option_values():
    question, _, answer = make_valid_rotation_case()

    errors = validate_rotation_question(
        question, [answer, 90, 180, 400], answer
    )

    assert any("integer angles" in e for e in errors)


def test_rotation_validator_rejects_non_dictionary_parameters():
    question, options, answer = make_valid_rotation_case()
    question["parameters"] = None

    errors = validate_rotation_question(question, options, answer)

    assert any("parameters must be a dictionary" in e for e in errors)


def test_rotation_validator_rejects_incorrect_supplied_answer():
    question, _, answer = make_valid_rotation_case()
    wrong_answer = (answer + 1) % 360
    options = [wrong_answer, answer, 45, 135]

    errors = validate_rotation_question(
        question, options, wrong_answer
    )

    assert any("supplied answer is incorrect" in e for e in errors)


def test_rotation_validator_rejects_answer_repeated_in_options():
    question, _, answer = make_valid_rotation_case()
    options = [answer, answer, 45, 135]

    errors = validate_rotation_question(
        question, options, answer
    )

    assert any("correct answer must appear exactly once" in e for e in errors)


# Additional count validator edge-case test

def test_count_validator_rejects_short_sequence():
    from engine.validator import validate_count_question

    question = {
        "family": "changing_count",
        "rule_type": "count",
        "difficulty": "easy",
        "sequence": [1],
        "parameters": {
            "start_count": 1,
            "step": 1,
            "sequence_length": 1,
            "maximum": 6,
        },
    }

    errors = validate_count_question(question, [1, 2, 3, 4], 2)

    assert any("at least two count values" in e for e in errors)


# Additional central geometry validator edge-case tests

def test_central_geometry_validator_rejects_non_list_options():
    errors = validator.validate_question(
        {"rule_type": "geometry"},
        None,
        {"vertical": True}
    )

    assert errors == ["Options must be a list."]


def test_central_geometry_validator_rejects_repeated_correct_answer():
    correct_answer = {"vertical": True}
    options = [
        {"vertical": False},
        correct_answer,
        {"horizontal": True},
        correct_answer,
    ]

    errors = validator.validate_question(
        {"rule_type": "geometry"},
        options,
        correct_answer
    )

    assert errors == [
        "The correct answer must appear exactly once in options."
    ]
