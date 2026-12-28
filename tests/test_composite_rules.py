
import pytest

from engine.composite_rules import (
    build_visual_state,
    generate_visual_sequence,
)


def test_combines_shape_color_and_rotation():
    config = {
        "shape": {"start": "triangle", "step": 1},
        "color": {"start": "red", "step": 1},
        "rotation": {
            "start_angle": 0,
            "step_angle": 90,
        },
    }

    state = build_visual_state(1, config)

    assert state["shape"] == "circle"
    assert state["color"] == "blue"
    assert state["angle"] == 90


def test_combines_count_and_size():
    config = {
        "count": {
            "start": 1,
            "step": 1,
            "maximum": 6,
        },
        "size": {
            "start": 40,
            "step": 10,
        },
    }

    state = build_visual_state(2, config)

    assert state["count"] == 3
    assert state["size"] == 60


def test_combines_all_visual_rules():
    config = {
        "shape": {"start": "triangle", "step": 1},
        "color": {"start": "red", "step": 1},
        "rotation": {
            "start_angle": 0,
            "step_angle": 90,
        },
        "count": {"start": 1, "step": 1},
        "size": {"start": 40, "step": 10},
        "position": {
            "start_x": 0,
            "start_y": 0,
            "step_x": 5,
            "step_y": 5,
        },
        "symmetry": {
            "horizontal_every": 2,
            "vertical_every": 3,
        },
    }

    state = build_visual_state(1, config)

    assert state["shape"] == "circle"
    assert state["color"] == "blue"
    assert state["angle"] == 90
    assert state["count"] == 2
    assert state["size"] == 50
    assert state["x"] == 5
    assert state["y"] == 5
    assert state["symmetry"]["horizontal"] is True
    assert state["symmetry"]["vertical"] is False


def test_generates_visual_sequence():
    config = {
        "shape": {"start": "triangle", "step": 1},
    }

    sequence = generate_visual_sequence(3, config)

    assert len(sequence) == 3
    assert sequence[0]["shape"] == "triangle"
    assert sequence[1]["shape"] == "circle"
    assert sequence[2]["shape"] == "square"


def test_rejects_invalid_index():
    with pytest.raises(ValueError):
        build_visual_state(-1, {})


def test_rejects_invalid_sequence_length():
    with pytest.raises(ValueError):
        generate_visual_sequence(0, {})

def test_rejects_unknown_rule():
    with pytest.raises(ValueError):
        build_visual_state(0, {"unknown": {}})


def test_rejects_empty_config():
    with pytest.raises(ValueError):
        build_visual_state(0, {})


def test_rejects_missing_rule_parameter():
    config = {
        "shape": {"start": "triangle"}
    }

    with pytest.raises(ValueError):
        build_visual_state(0, config)


def test_rejects_non_dictionary_rule_parameters():
    config = {
        "shape": "triangle"
    }

    with pytest.raises(ValueError):
        build_visual_state(0, config)


def test_rejects_unexpected_rule_parameter():
    config = {
        "shape": {
            "start": "triangle",
            "step": 1,
            "unknown": 5,
        }
    }

    with pytest.raises(ValueError):
        build_visual_state(0, config)

def test_rejects_unexpected_symmetry_parameter():
    config = {
        "symmetry": {
            "horizontal_every": 2,
            "unknown": 5,
        }
    }

    with pytest.raises(ValueError):
        build_visual_state(0, config)

def test_rejects_non_finite_position_values():
    config = {
        "position": {
            "start_x": float("nan"),
            "start_y": 0,
            "step_x": 1,
            "step_y": 1,
        }
    }

    with pytest.raises(ValueError):
        build_visual_state(0, config)
