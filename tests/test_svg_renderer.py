
import pytest

from renderer.svg_renderer import (
    render_shape_svg,
    render_rotation_svg,
    render_count_svg,
    render_matrix_svg,
    render_visual_state,
)


@pytest.mark.parametrize(
    "shape",
    ["triangle", "circle", "square", "diamond", "star", "hexagon"],
)
def test_render_shape_svg_supports_all_shapes(shape):
    svg = render_shape_svg(shape)

    assert "<svg" in svg
    assert "</svg>" in svg
    assert 'role="img"' in svg
    assert f"width=\"100\"" in svg


def test_render_shape_svg_uses_custom_color():
    svg = render_shape_svg("circle", color="red")

    assert "#F4A6A6" in svg


def test_render_shape_svg_uses_default_shape_color():
    svg = render_shape_svg("triangle")

    assert "#DDE4FF" in svg


def test_render_shape_svg_normalizes_angle():
    svg = render_shape_svg("square", angle=450)

    assert "rotated 90 degrees" in svg
    assert "rotate(90 50 50)" in svg


def test_render_shape_svg_rejects_unknown_shape():
    with pytest.raises(ValueError, match="Unknown shape"):
        render_shape_svg("pentagon")


def test_render_shape_svg_rejects_invalid_angle():
    with pytest.raises(ValueError, match="Angle must be an integer"):
        render_shape_svg("circle", angle=45.5)


@pytest.mark.parametrize("size", [10, 19, 20.5, True])
def test_render_shape_svg_rejects_invalid_size(size):
    with pytest.raises(ValueError, match="Size must be an integer"):
        render_shape_svg("circle", size=size)


def test_render_shape_svg_rejects_unknown_color():
    with pytest.raises(ValueError, match="Unknown color"):
        render_shape_svg("circle", color="black")


def test_render_rotation_svg_uses_triangle():
    svg = render_rotation_svg(90, size=120)

    assert "Triangle, rotated 90 degrees" in svg
    assert 'width="120"' in svg


@pytest.mark.parametrize("count", [1, 2, 3, 4, 5, 6])
def test_render_count_svg_supports_valid_counts(count):
    svg = render_count_svg(count)

    assert "<svg" in svg
    assert "</svg>" in svg
    assert f'aria-label="{count} Circle shapes"' in svg


def test_render_count_svg_supports_custom_shape():
    svg = render_count_svg(3, shape="star")

    assert 'aria-label="3 Star shapes"' in svg


@pytest.mark.parametrize("count", [0, 7, -1, 2.5, True])
def test_render_count_svg_rejects_invalid_count(count):
    with pytest.raises(ValueError, match="Count must be an integer"):
        render_count_svg(count)


@pytest.mark.parametrize("size", [50, 99, 100.5, True])
def test_render_count_svg_rejects_invalid_size(size):
    with pytest.raises(ValueError, match="Size must be an integer"):
        render_count_svg(2, size=size)


def test_render_count_svg_rejects_unknown_shape():
    with pytest.raises(ValueError, match="Unknown shape"):
        render_count_svg(2, shape="pentagon")


def test_render_matrix_svg_renders_missing_cell():
    matrix = [
        ["triangle", "circle"],
        ["square", None],
    ]

    svg = render_matrix_svg(matrix)

    assert "2 by 2 visual matrix question" in svg
    assert "?" in svg
    assert "</svg>" in svg


def test_render_matrix_svg_rejects_invalid_matrix():
    with pytest.raises(ValueError, match="Matrix must be a 2x2 list"):
        render_matrix_svg([["triangle", "circle"]])


def test_render_matrix_svg_rejects_invalid_cell_size():
    matrix = [["triangle", "circle"], ["square", None]]

    with pytest.raises(ValueError, match="Cell size must be an integer"):
        render_matrix_svg(matrix, cell_size=40)


def test_render_matrix_svg_rejects_non_missing_bottom_right():
    matrix = [
        ["triangle", "circle"],
        ["square", "star"],
    ]

    with pytest.raises(ValueError, match="bottom-right cell"):
        render_matrix_svg(matrix)


def test_render_visual_state_uses_default_values():
    svg = render_visual_state({})

    assert "Combined visual shape" in svg
    assert "#A9C7FF" in svg


def test_render_visual_state_supports_custom_properties():
    svg = render_visual_state({
        "shape": "star",
        "color": "red",
        "angle": 45,
        "size": 50,
        "x": 5,
        "y": -5,
        "count": 2,
        "symmetry": {
            "horizontal": True,
            "vertical": True,
        },
    })

    assert 'transform="rotate(45 50 50)"' in svg
    assert "#F4A6A6" in svg
    assert "translate(100 0) scale(-1 1)" in svg
    assert "translate(0 100) scale(1 -1)" in svg


@pytest.mark.parametrize(
    "state",
    [None, "invalid", []],
)
def test_render_visual_state_rejects_non_dictionary(state):
    with pytest.raises(ValueError, match="State must be a dictionary"):
        render_visual_state(state)


def test_render_visual_state_rejects_unknown_shape():
    with pytest.raises(ValueError, match="Unknown shape"):
        render_visual_state({"shape": "pentagon"})


def test_render_visual_state_rejects_unknown_color():
    with pytest.raises(ValueError, match="Unknown color"):
        render_visual_state({"color": "black"})


def test_render_visual_state_rejects_invalid_angle():
    with pytest.raises(ValueError, match="Angle must be an integer"):
        render_visual_state({"angle": 30.5})


@pytest.mark.parametrize("size", [10, 121, 20.5, True])
def test_render_visual_state_rejects_invalid_size(size):
    with pytest.raises(ValueError, match="Size must be between"):
        render_visual_state({"size": size})


@pytest.mark.parametrize("count", [0, 7, 2.5, True])
def test_render_visual_state_rejects_invalid_count(count):
    with pytest.raises(ValueError, match="Count must be between"):
        render_visual_state({"count": count})


@pytest.mark.parametrize("canvas_size", [100, 149, 200.5, True])
def test_render_visual_state_rejects_invalid_canvas_size(canvas_size):
    with pytest.raises(ValueError, match="Canvas size must be"):
        render_visual_state({}, canvas_size=canvas_size)


def test_render_visual_state_rejects_non_numeric_position():
    with pytest.raises(ValueError, match="Position coordinates must be numeric"):
        render_visual_state({"x": "invalid"})


def test_render_visual_state_rejects_invalid_symmetry_type():
    with pytest.raises(ValueError, match="Symmetry must be a dictionary"):
        render_visual_state({"symmetry": True})


def test_render_visual_state_rejects_non_boolean_symmetry():
    with pytest.raises(ValueError, match="Symmetry values must be boolean"):
        render_visual_state({
            "symmetry": {
                "horizontal": 1,
                "vertical": False,
            }
        })


def test_render_visual_state_rejects_shapes_that_do_not_fit():
    with pytest.raises(ValueError, match="do not fit"):
        render_visual_state({
            "size": 100,
            "count": 2,
        })


def test_render_visual_state_rejects_vertical_boundary_overflow():
    with pytest.raises(ValueError, match="exceeds canvas boundaries"):
        render_visual_state({"y": 100})


def test_render_visual_state_rejects_horizontal_boundary_overflow():
    with pytest.raises(ValueError, match="exceeds canvas boundaries"):
        render_visual_state({"x": 100})


def test_render_visual_state_supports_multiple_shapes_without_symmetry():
    svg = render_visual_state({
        "count": 3,
        "size": 30,
        "symmetry": {
            "horizontal": False,
            "vertical": False,
        },
    })

    assert svg.count("<svg x=") == 3
    @pytest.mark.parametrize(
        "coordinate",
        [float("inf"), float("-inf"), float("nan")],
    )
    def test_render_visual_state_rejects_non_finite_x(coordinate):
        with pytest.raises(ValueError, match="Position coordinates must be finite"):
            render_visual_state({"x": coordinate})


    @pytest.mark.parametrize(
        "coordinate",
        [float("inf"), float("-inf"), float("nan")],
    )
    def test_render_visual_state_rejects_non_finite_y(coordinate):
        with pytest.raises(ValueError, match="Position coordinates must be finite"):
            render_visual_state({"y": coordinate})
