import pytest

from renderer.geometry_renderer import render_geometry_svg


def test_renderer_returns_valid_svg_structure():
    svg = render_geometry_svg()

    assert svg.startswith("<svg")
    assert svg.endswith("</svg>")
    assert 'role="img"' in svg
    assert 'aria-label="Geometric line pattern"' in svg


def test_renderer_draws_outer_square():
    svg = render_geometry_svg(size=160)

    assert '<rect x="12" y="12"' in svg
    assert 'width="136" height="136"' in svg


def test_renderer_draws_vertical_line():
    svg = render_geometry_svg(vertical=True)

    assert 'x1="80" y1="12" x2="80" y2="148"' in svg


def test_renderer_draws_horizontal_line():
    svg = render_geometry_svg(horizontal=True)

    assert 'x1="12" y1="80" x2="148" y2="80"' in svg


def test_renderer_draws_descending_diagonal():
    svg = render_geometry_svg(diagonal="descending")

    assert 'x1="12" y1="12" x2="148" y2="148"' in svg


def test_renderer_draws_ascending_diagonal():
    svg = render_geometry_svg(diagonal="ascending")

    assert 'x1="12" y1="148" x2="148" y2="12"' in svg


def test_renderer_draws_both_diagonals():
    svg = render_geometry_svg(diagonal="both")

    assert 'x1="12" y1="12" x2="148" y2="148"' in svg
    assert 'x1="12" y1="148" x2="148" y2="12"' in svg


def test_renderer_can_combine_all_lines():
    svg = render_geometry_svg(
        diagonal="both",
        vertical=True,
        horizontal=True,
    )

    assert svg.count("<line") == 4


def test_renderer_respects_custom_size():
    svg = render_geometry_svg(size=200)

    assert 'width="200" height="200"' in svg
    assert 'viewBox="0 0 200 200"' in svg


@pytest.mark.parametrize(
    "diagonal",
    ["invalid", "left", "right", None, 123],
)
def test_renderer_rejects_invalid_diagonal(diagonal):
    with pytest.raises(ValueError):
        render_geometry_svg(diagonal=diagonal)


@pytest.mark.parametrize(
    "vertical",
    [1, 0, "true", None, [],],
)
def test_renderer_rejects_invalid_vertical(vertical):
    with pytest.raises(ValueError):
        render_geometry_svg(vertical=vertical)


@pytest.mark.parametrize(
    "horizontal",
    [1, 0, "false", None, [],],
)
def test_renderer_rejects_invalid_horizontal(horizontal):
    with pytest.raises(ValueError):
        render_geometry_svg(horizontal=horizontal)


@pytest.mark.parametrize(
    "size",
    [0, 20, 59, 60.5, "160", None, True],
)
def test_renderer_rejects_invalid_size(size):
    with pytest.raises(ValueError):
        render_geometry_svg(size=size)
