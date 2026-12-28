
from engine import results


def test_leaderboard_ranks_by_percentage(tmp_path, monkeypatch):
    test_file = tmp_path / "results.json"

    monkeypatch.setattr(
        results,
        "RESULTS_FILE",
        test_file
    )

    # Sara: 9 correct out of 10 = 90%
    # Ali: 8 correct out of 10 = 80%
    # Mina: 9 correct out of 10 = 90%

    students = {
        "سارا": [True] * 9 + [False],
        "علی": [True] * 8 + [False] * 2,
        "مینا": [True] * 9 + [False]
    }

    for name, answers in students.items():
        for is_correct in answers:
            results.record_answer(
                student_name=name,
                question={
                    "difficulty": "easy",
                    "family": "shape_sequence",
                    "rule_type": "rotation",
                    "sequence": [0, 90, 180]
                },
                selected_answer=270 if is_correct else 180,
                correct_answer=270
            )

    leaderboard = results.get_leaderboard()

    assert len(leaderboard) == 3

    assert leaderboard[0]["student_name"] == "سارا"
    assert leaderboard[0]["percentage"] == 90.0
    assert leaderboard[0]["rank"] == 1

    assert leaderboard[1]["student_name"] == "مینا"
    assert leaderboard[1]["percentage"] == 90.0
    assert leaderboard[1]["rank"] == 1

    assert leaderboard[2]["student_name"] == "علی"
    assert leaderboard[2]["percentage"] == 80.0
    assert leaderboard[2]["rank"] == 3


def test_leaderboard_excludes_students_with_fewer_than_ten_answers(
    tmp_path, monkeypatch
):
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

    # Sara has only 9 answers and should not appear.
    for _ in range(9):
        results.record_answer(
            student_name="سارا",
            question=question,
            selected_answer=270,
            correct_answer=270
        )

    # Ali has 10 answers and should appear.
    for _ in range(10):
        results.record_answer(
            student_name="علی",
            question=question,
            selected_answer=270,
            correct_answer=270
        )

    leaderboard = results.get_leaderboard()

    assert len(leaderboard) == 1
    assert leaderboard[0]["student_name"] == "علی"
    assert leaderboard[0]["total_answered"] == 10


def test_leaderboard_rejects_invalid_minimum(tmp_path, monkeypatch):
    test_file = tmp_path / "results.json"

    monkeypatch.setattr(
        results,
        "RESULTS_FILE",
        test_file
    )

    try:
        results.get_leaderboard(min_answers=0)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for min_answers=0")
