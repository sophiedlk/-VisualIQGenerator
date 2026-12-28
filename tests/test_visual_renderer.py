import pytest

from renderer.svg_renderer import render_visual_state


from renderer.svg_renderer import (
    render_shape_svg,
    render_visual_state,
)


def test_render_shape_with_custom_color():
    svg = render_shape_svg("circle", color="red")

    assert "<svg" in svg
    assert "#F4A6A6" in svg


def test_render_visual_state_returns_svg():
    state = {
        "shape": "triangle",
        "color": "blue",
        "angle": 90,
        "size": 60,
        "count": 1,
    }

    svg = render_visual_state(state)

    assert "<svg" in svg
    assert "</svg>" in svg
    assert "#A9C7FF" in svg
    assert "rotate(90" in svg


def test_render_visual_state_with_multiple_shapes():
    state = {
        "shape": "circle",
        "color": "green",
        "count": 3,
    }

    svg = render_visual_state(state)

    assert svg.count('<svg x=') == 3
    assert "#A8E6C1" in svg


def test_render_visual_state_with_horizontal_symmetry():
    state = {
        "shape": "square",
        "symmetry": {
            "horizontal": True,
            "vertical": False,
        },
    }

    svg = render_visual_state(state)

    assert "scale(-1 1)" in svg


def test_render_visual_state_with_vertical_symmetry():
    state = {
        "shape": "square",
        "symmetry": {
            "horizontal": False,
            "vertical": True,
        },
    }

    svg = render_visual_state(state)

    assert "scale(1 -1)" in svg


def test_render_visual_state_rejects_unknown_shape():
    with pytest.raises(ValueError):
        render_visual_state({"shape": "unknown"})


def test_render_visual_state_rejects_unknown_color():
    with pytest.raises(ValueError):
        render_visual_state({"color": "pink"})


def test_render_visual_state_rejects_invalid_count():
    with pytest.raises(ValueError):
        render_visual_state({"count": 0})


def test_render_visual_state_rejects_invalid_size():
    with pytest.raises(ValueError):
        render_visual_state({"size": 10})


def test_renderer_rejects_non_finite_position():
    state = {
        "shape": "circle",
        "color": "blue",
        "x": float("inf"),
        "y": 0,
    }

    with pytest.raises(ValueError):
        render_visual_state(state)
