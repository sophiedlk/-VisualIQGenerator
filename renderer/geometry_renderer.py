
"""Render geometric line patterns as SVG images."""


def render_geometry_svg(
    diagonal="none",
    vertical=False,
    horizontal=False,
    size=160,
):
    """Render a square with configurable internal lines."""

    allowed_diagonals = {
        "none",
        "descending",
        "ascending",
        "both",
    }

    if diagonal not in allowed_diagonals:
        raise ValueError(
            f"Unsupported diagonal: {diagonal}"
        )

    if type(vertical) is not bool:
        raise ValueError("vertical must be a boolean.")

    if type(horizontal) is not bool:
        raise ValueError("horizontal must be a boolean.")

    if type(size) is not int or size < 60:
        raise ValueError(
            "Size must be an integer of at least 60."
        )

    margin = 12
    start = margin
    end = size - margin
    middle = size // 2

    lines = []

    # Outer square.
    lines.append(
        f'<rect x="{start}" y="{start}" '
        f'width="{end - start}" height="{end - start}" '
        'fill="white" stroke="#222222" stroke-width="3"/>'
    )

    # Vertical and horizontal lines.
    if vertical:
        lines.append(
            f'<line x1="{middle}" y1="{start}" '
            f'x2="{middle}" y2="{end}" '
            'stroke="#222222" stroke-width="3"/>'
        )

    if horizontal:
        lines.append(
            f'<line x1="{start}" y1="{middle}" '
            f'x2="{end}" y2="{middle}" '
            'stroke="#222222" stroke-width="3"/>'
        )

    # Diagonal lines.
    if diagonal in ("descending", "both"):
        lines.append(
            f'<line x1="{start}" y1="{start}" '
            f'x2="{end}" y2="{end}" '
            'stroke="#222222" stroke-width="3"/>'
        )

    if diagonal in ("ascending", "both"):
        lines.append(
            f'<line x1="{start}" y1="{end}" '
            f'x2="{end}" y2="{start}" '
            'stroke="#222222" stroke-width="3"/>'
        )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{size}" height="{size}" '
        f'viewBox="0 0 {size} {size}" '
        'role="img" aria-label="Geometric line pattern">'
        + "".join(lines)
        + "</svg>"
    )
