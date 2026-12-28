
from engine import results


def test_record_and_load_answer(tmp_path, monkeypatch):
    test_file = tmp_path / "results.json"

    monkeypatch.setattr(
        results,
        "RESULTS_FILE",
        test_file
    )

    question = {
        "difficulty": "easy",
        "family": "shape_sequence",
        "rule_type": "rotation",
        "sequence": [0, 90, 180]
    }

    record = results.record_answer(
        student_name="سارا",
        question=question,
        selected_answer=270,
        correct_answer=270
    )

    saved_results = results.load_results()

    assert len(saved_results) == 1
    assert record["student_name"] == "سارا"
    assert record["is_correct"] is True
    assert saved_results[0]["selected_answer"] == 270


def test_incorrect_answer_is_recorded(tmp_path, monkeypatch):
    test_file = tmp_path / "results.json"

    monkeypatch.setattr(
        results,
        "RESULTS_FILE",
        test_file
    )

    question = {
        "difficulty": "easy",
        "family": "shape_sequence",
        "rule_type": "rotation",
        "sequence": [0, 90, 180]
    }

    results.record_answer(
        student_name="سارا",
        question=question,
        selected_answer=180,
        correct_answer=270
    )

    saved_results = results.load_results()

    assert len(saved_results) == 1
    assert saved_results[0]["is_correct"] is False


def test_student_statistics(tmp_path, monkeypatch):
    test_file = tmp_path / "results.json"

    monkeypatch.setattr(
        results,
        "RESULTS_FILE",
        test_file
    )

    question = {
        "difficulty": "easy",
        "family": "shape_sequence",
        "rule_type": "rotation",
        "sequence": [0, 90, 180]
    }

    # Two correct answers and one incorrect answer.
    for selected_answer in [270, 180, 270]:
        results.record_answer(
            student_name="سارا",
            question=question,
            selected_answer=selected_answer,
            correct_answer=270
        )

    stats = results.get_student_stats("سارا")

    assert stats["total_answered"] == 3
    assert stats["correct"] == 2
    assert stats["incorrect"] == 1
    assert stats["percentage"] == 66.67


def test_students_have_separate_statistics(tmp_path, monkeypatch):
    test_file = tmp_path / "results.json"

    monkeypatch.setattr(
        results,
        "RESULTS_FILE",
        test_file
    )

    question = {
        "difficulty": "easy",
        "family": "shape_sequence",
        "rule_type": "rotation",
        "sequence": [0, 90, 180]
    }

    results.record_answer(
        student_name="سارا",
        question=question,
        selected_answer=270,
        correct_answer=270
    )

    results.record_answer(
        student_name="علی",
        question=question,
        selected_answer=180,
        correct_answer=270
    )

    sara_stats = results.get_student_stats("سارا")
    ali_stats = results.get_student_stats("علی")

    assert sara_stats["correct"] == 1
    assert sara_stats["incorrect"] == 0

    assert ali_stats["correct"] == 0
    assert ali_stats["incorrect"] == 1
