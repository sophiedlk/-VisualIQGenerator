from engine.composite_rules import build_visual_state
from renderer.svg_renderer import render_visual_state


def test_composite_rules_to_svg():

    config = {
        "shape": {
            "start": "triangle",
            "step": 1,
        },
        "color": {
            "start": "red",
            "step": 1,
        },
        "rotation": {
            "start_angle": 0,
            "step_angle": 90,
        },
        "count": {
            "start": 2,
            "step": 1,
        },
        "size": {
            "start": 40,
            "step": 10,
        },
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

    svg = render_visual_state(state)

    assert state["shape"] == "circle"
    assert state["color"] == "blue"
    assert state["angle"] == 90
    assert state["count"] == 3
    assert state["size"] == 50
    assert state["x"] == 5
    assert state["y"] == 5
    assert state["symmetry"] == {
        "horizontal": True,
        "vertical": False
    }
    assert isinstance(svg, str)
    assert "<svg" in svg
    assert "</svg>" in svg
    assert "triangle" not in svg or "aria-label" in svg
