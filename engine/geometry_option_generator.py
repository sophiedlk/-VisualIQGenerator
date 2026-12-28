
"""Generate answer options for geometric line-sequence questions."""

import random


def _state_key(state):
    """Create a stable key for comparing geometric states."""
    return (
        state["diagonal"],
        state["vertical"],
        state["horizontal"],
    )


def _toggle_diagonal(diagonal):
    """Return a different diagonal configuration."""
    choices = ("none", "descending", "ascending", "both")
    return [value for value in choices if value != diagonal]


def _make_distractors(answer):
    """Create candidate wrong answers by changing one feature."""
    candidates = []

    # Change the diagonal configuration.
    for diagonal in _toggle_diagonal(answer["diagonal"]):
        candidates.append({
            "diagonal": diagonal,
            "vertical": answer["vertical"],
            "horizontal": answer["horizontal"],
        })

    # Toggle the vertical line.
    candidates.append({
        "diagonal": answer["diagonal"],
        "vertical": not answer["vertical"],
        "horizontal": answer["horizontal"],
    })

    # Toggle the horizontal line.
    candidates.append({
        "diagonal": answer["diagonal"],
        "vertical": answer["vertical"],
        "horizontal": not answer["horizontal"],
    })

    return candidates


def generate_geometry_options(correct_answer, seed=None):
    """
    Return four distinct options and the correct option index.

    The correct answer is included exactly once.
    """
    required_keys = {"diagonal", "vertical", "horizontal"}

    if not isinstance(correct_answer, dict):
        raise ValueError("correct_answer must be a dictionary.")

    if set(correct_answer) != required_keys:
        raise ValueError("correct_answer has an invalid structure.")

    if correct_answer["diagonal"] not in (
        "none", "descending", "ascending", "both"
    ):
        raise ValueError("Invalid diagonal value.")

    if type(correct_answer["vertical"]) is not bool:
        raise ValueError("vertical must be a boolean.")

    if type(correct_answer["horizontal"]) is not bool:
        raise ValueError("horizontal must be a boolean.")

    rng = random.Random(seed)
    correct_key = _state_key(correct_answer)

    unique_candidates = {
        _state_key(candidate): candidate
        for candidate in _make_distractors(correct_answer)
        if _state_key(candidate) != correct_key
    }

    distractors = list(unique_candidates.values())

    if len(distractors) < 3:
        raise ValueError("Could not generate three distinct distractors.")

    distractors = rng.sample(distractors, 3)
    options = distractors + [correct_answer.copy()]
    rng.shuffle(options)

    correct_index = next(
        index
        for index, option in enumerate(options)
        if _state_key(option) == correct_key
    )

    return {
        "options": options,
        "correct_index": correct_index,
    }
