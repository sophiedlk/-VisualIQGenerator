import pytest

from renderer.svg_renderer import (
    render_shape_svg,
    render_visual_state,
)


@pytest.mark.parametrize(
    "angle",
    [0, 90, 180, 270],
)
def test_triangle_rotation(angle):
    svg = render_shape_svg(
        shape="triangle",
        angle=angle,
        size=100,
        color="blue",
    )

    assert f"rotate({angle} 50 50)" in svg

def test_horizontal_symmetry():
    svg = render_visual_state({
        "shape": "triangle",
        "symmetry": {
            "horizontal": True,
            "vertical": False,
        },
    })

    assert "translate(100 0) scale(-1 1)" in svg


def test_vertical_symmetry():
    svg = render_visual_state({
        "shape": "triangle",
        "symmetry": {
            "horizontal": False,
            "vertical": True,
        },
    })

    assert "translate(0 100) scale(1 -1)" in svg


def test_both_symmetries():
    svg = render_visual_state({
        "shape": "triangle",
        "symmetry": {
            "horizontal": True,
            "vertical": True,
        },
    })

    assert "translate(100 0) scale(-1 1)" in svg
    assert "translate(0 100) scale(1 -1)" in svg
