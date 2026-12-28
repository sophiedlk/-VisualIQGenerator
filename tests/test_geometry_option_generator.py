import pytest

from engine.geometry_option_generator import generate_geometry_options


VALID_DIAGONALS = (
    "none",
    "descending",
    "ascending",
    "both",
)

VALID_LINE_STATES = (
    (False, False),
    (False, True),
    (True, False),
    (True, True),
)


@pytest.mark.parametrize("diagonal", VALID_DIAGONALS)
@pytest.mark.parametrize(
    ("vertical", "horizontal"),
    VALID_LINE_STATES,
)
def test_all_valid_states_generate_four_unique_options(
    diagonal,
    vertical,
    horizontal,
):
    answer = {
        "diagonal": diagonal,
        "vertical": vertical,
        "horizontal": horizontal,
    }

    result = generate_geometry_options(answer, seed=42)
    options = result["options"]

    keys = {
        (
            option["diagonal"],
            option["vertical"],
            option["horizontal"],
        )
        for option in options
    }

    assert len(options) == 4
    assert len(keys) == 4
    assert sum(option == answer for option in options) == 1
    assert options[result["correct_index"]] == answer


def test_options_are_reproducible_with_same_seed():
    answer = {
        "diagonal": "ascending",
        "vertical": True,
        "horizontal": False,
    }

    first = generate_geometry_options(answer, seed=42)
    second = generate_geometry_options(answer, seed=42)

    assert first == second


def test_options_can_differ_with_different_seeds():
    answer = {
        "diagonal": "ascending",
        "vertical": True,
        "horizontal": False,
    }

    results = {
        str(generate_geometry_options(answer, seed=seed))
        for seed in range(20)
    }

    assert len(results) > 1


@pytest.mark.parametrize(
    "answer",
    [
        None,
        [],
        "invalid",
        42,
    ],
)
def test_rejects_non_dictionary_answer(answer):
    with pytest.raises(ValueError, match="dictionary"):
        generate_geometry_options(answer)


@pytest.mark.parametrize(
    "answer",
    [
        {},
        {"diagonal": "none", "vertical": False},
        {
            "diagonal": "none",
            "vertical": False,
            "horizontal": False,
            "extra": True,
        },
    ],
)
def test_rejects_invalid_answer_structure(answer):
    with pytest.raises(ValueError, match="invalid structure"):
        generate_geometry_options(answer)


@pytest.mark.parametrize(
    "diagonal",
    [
        None,
        "",
        "invalid",
        1,
        True,
    ],
)
def test_rejects_invalid_diagonal(diagonal):
    answer = {
        "diagonal": diagonal,
        "vertical": False,
        "horizontal": False,
    }

    with pytest.raises(ValueError, match="Invalid diagonal"):
        generate_geometry_options(answer)


@pytest.mark.parametrize(
    "vertical",
    [
        0,
        1,
        None,
        "true",
        [],
    ],
)
def test_rejects_non_boolean_vertical(vertical):
    answer = {
        "diagonal": "none",
        "vertical": vertical,
        "horizontal": False,
    }

    with pytest.raises(ValueError, match="vertical must be a boolean"):
        generate_geometry_options(answer)


@pytest.mark.parametrize(
    "horizontal",
    [
        0,
        1,
        None,
        "false",
        [],
    ],
)
def test_rejects_non_boolean_horizontal(horizontal):
    answer = {
        "diagonal": "none",
        "vertical": False,
        "horizontal": horizontal,
    }

    with pytest.raises(ValueError, match="horizontal must be a boolean"):
        generate_geometry_options(answer)
