import math
"""رسم شکل‌های هندسی و الگوهای تصویری با SVG."""

SHAPE_COLORS = {
    "triangle": "#DDE4FF",
    "circle": "#D9F5E5",
    "square": "#FFE6CC",
    "diamond": "#F4DFFF",
    "star": "#FFF0B3",
    "hexagon": "#D6F1F5",
}

SHAPE_LABELS = {
    "triangle": "Triangle",
    "circle": "Circle",
    "square": "Square",
    "diamond": "Diamond",
    "star": "Star",
    "hexagon": "Hexagon",
}

SVG_COLORS = {
    "red": "#F4A6A6",
    "blue": "#A9C7FF",
    "green": "#A8E6C1",
    "yellow": "#FFE08A",
    "purple": "#D8B4F8",
    "orange": "#FFC18A",
}


def render_shape_svg(shape, angle=0, size=100, color=None):
    """یک شکل هندسی را با زاویه و رنگ دلخواه به SVG تبدیل می‌کند."""

    if shape not in SHAPE_COLORS:
        raise ValueError(f"Unknown shape: {shape}")

    if type(angle) is not int:
        raise ValueError("Angle must be an integer.")

    if type(size) is not int or size < 20:
        raise ValueError("Size must be an integer of at least 20.")

    if color is not None:
        if color not in SVG_COLORS:
            raise ValueError(f"Unknown color: {color}")
        fill = SVG_COLORS[color]
    else:
        fill = SHAPE_COLORS[shape]

    angle %= 360
    label = SHAPE_LABELS[shape]

    if shape == "triangle":
        drawing = """
            <polygon points="50,12 15,82 85,82"
                fill="{fill}" stroke="#3346A8"
                stroke-width="3" stroke-linejoin="round"/>
        """
    elif shape == "circle":
        drawing = """
            <circle cx="50" cy="50" r="32"
                fill="{fill}" stroke="#3346A8" stroke-width="3"/>
        """
    elif shape == "square":
        drawing = """
            <rect x="20" y="20" width="60" height="60"
                fill="{fill}" stroke="#3346A8" stroke-width="3"/>
        """
    elif shape == "diamond":
        drawing = """
            <polygon points="50,12 86,50 50,88 14,50"
                fill="{fill}" stroke="#3346A8"
                stroke-width="3" stroke-linejoin="round"/>
        """
    elif shape == "star":
        drawing = """
            <polygon points="50,10 61,38 91,38
                67,56 76,86 50,68 24,86 33,56
                9,38 39,38"
                fill="{fill}" stroke="#3346A8"
                stroke-width="3" stroke-linejoin="round"/>
        """
    else:
        drawing = """
            <polygon points="30,16 70,16 90,50
                70,84 30,84 10,50"
                fill="{fill}" stroke="#3346A8"
                stroke-width="3" stroke-linejoin="round"/>
        """

    drawing = drawing.format(fill=fill)

    return f"""
    <svg xmlns="http://www.w3.org/2000/svg"
         width="{size}" height="{size}"
         viewBox="0 0 100 100"
         role="img" aria-label="{label}, rotated {angle} degrees">
        <rect x="1" y="1" width="98" height="98" rx="10"
              fill="#F8F9FC" stroke="#DCE1ED"/>
        <g transform="rotate({angle} 50 50)">
            {drawing}
            <circle cx="50" cy="50" r="4" fill="#E76F00"/>
        </g>
    </svg>
    """


def render_rotation_svg(angle, size=100):
    """رسم مثلث چرخان؛ برای سازگاری با کدهای قبلی."""

    return render_shape_svg("triangle", angle=angle, size=size)


def render_count_svg(count, shape="circle", size=240):
    """رسم چند شکل هندسی کنار هم برای سؤال‌های تغییر تعداد."""

    if type(count) is not int or not 1 <= count <= 6:
        raise ValueError("Count must be an integer from 1 to 6.")

    if type(size) is not int or size < 100:
        raise ValueError("Size must be an integer of at least 100.")

    if shape not in SHAPE_COLORS:
        raise ValueError(f"Unknown shape: {shape}")

    padding = 12
    gap = 8

    item_size = (
        size - 2 * padding - (count - 1) * gap
    ) // count

    elements = []

    for index in range(count):
        x = padding + index * (item_size + gap)
        y = (size - item_size) // 2

        shape_svg = render_shape_svg(
            shape,
            angle=0,
            size=100,
        )

        inner_svg = (
            shape_svg
            .split("<svg", 1)[1]
            .split(">", 1)[1]
            .rsplit("</svg>", 1)[0]
        )

        elements.append(
            f"""
            <svg x="{x}" y="{y}"
                 width="{item_size}" height="{item_size}"
                 viewBox="0 0 100 100">
                {inner_svg}
            </svg>
            """
        )

    return f"""
    <svg xmlns="http://www.w3.org/2000/svg"
         width="{size}" height="{size}"
         viewBox="0 0 {size} {size}"
         role="img"
         aria-label="{count} {SHAPE_LABELS[shape]} shapes">
        <rect width="100%" height="100%"
              rx="12" fill="#F8F9FC"/>
        {''.join(elements)}
    </svg>
    """


def render_matrix_svg(matrix, cell_size=120):
    """رسم ماتریس تصویری ۲×۲ با یک خانه خالی."""

    if (
        not isinstance(matrix, list)
        or len(matrix) != 2
        or any(not isinstance(row, list) or len(row) != 2 for row in matrix)
    ):
        raise ValueError("Matrix must be a 2x2 list.")

    if type(cell_size) is not int or cell_size < 60:
        raise ValueError("Cell size must be an integer of at least 60.")

    if matrix[1][1] is not None:
        raise ValueError("The bottom-right cell must be missing.")

    cell_gap = 8
    padding = 8
    total_size = 2 * cell_size + cell_gap + 2 * padding

    cells = []

    for row_index, row in enumerate(matrix):
        for col_index, shape in enumerate(row):
            x = padding + col_index * (cell_size + cell_gap)
            y = padding + row_index * (cell_size + cell_gap)

            if shape is None:
                content = """
                    <rect x="4" y="4" width="92" height="92"
                          rx="10" fill="#FFFFFF"
                          stroke="#6478D9" stroke-width="3"
                          stroke-dasharray="7 5"/>
                    <text x="50" y="62" text-anchor="middle"
                          font-size="38" font-weight="bold"
                          fill="#3346A8">?</text>
                """
            else:
                shape_svg = render_shape_svg(shape, size=100)
                content = (
                    shape_svg.split("<svg", 1)[1]
                    .split(">", 1)[1]
                    .rsplit("</svg>", 1)[0]
                )

            cells.append(
                f"""
                <svg x="{x}" y="{y}"
                     width="{cell_size}" height="{cell_size}"
                     viewBox="0 0 100 100">
                    {content}
                </svg>
                """
            )

    return f"""
    <svg xmlns="http://www.w3.org/2000/svg"
         width="{total_size}" height="{total_size}"
         viewBox="0 0 {total_size} {total_size}"
         role="img" aria-label="2 by 2 visual matrix question">
        <rect width="100%" height="100%"
              rx="12" fill="#F8F9FC"/>
        {''.join(cells)}
    </svg>
    """


def render_visual_state(state, canvas_size=200):
    """رسم یک وضعیت تصویری ترکیبی با SVG."""

    if not isinstance(state, dict):
        raise ValueError("State must be a dictionary.")

    shape = state.get("shape", "circle")
    color = state.get("color", "blue")
    angle = state.get("angle", 0)
    size = state.get("size", 60)
    x = state.get("x", 0)
    y = state.get("y", 0)
    count = state.get("count", 1)

    symmetry = state.get(
        "symmetry",
        {"horizontal": False, "vertical": False},
    )

    if shape not in SHAPE_COLORS:
        raise ValueError(f"Unknown shape: {shape}")

    if color not in SVG_COLORS:
        raise ValueError(f"Unknown color: {color}")

    if type(angle) is not int:
        raise ValueError("Angle must be an integer.")

    if type(size) is not int or not 20 <= size <= 120:
        raise ValueError("Size must be between 20 and 120.")

    if type(count) is not int or not 1 <= count <= 6:
        raise ValueError("Count must be between 1 and 6.")

    if type(canvas_size) is not int or canvas_size < 150:
        raise ValueError("Canvas size must be at least 150.")

    if type(x) not in (int, float) or type(y) not in (int, float):
        raise ValueError("Position coordinates must be numeric.")

    if not math.isfinite(x) or not math.isfinite(y):
        raise ValueError("Position coordinates must be finite.")

    if not isinstance(symmetry, dict):
        raise ValueError("Symmetry must be a dictionary.")

    horizontal = symmetry.get("horizontal", False)
    vertical = symmetry.get("vertical", False)

    if type(horizontal) is not bool or type(vertical) is not bool:
        raise ValueError("Symmetry values must be boolean.")

    margin = 10

    available_width = canvas_size - (2 * margin)

    required_width = count * size

    if required_width > available_width:
        raise ValueError(
            "Shapes do not fit inside the canvas without overlap."
        )

    if count == 1:
        center_positions = [canvas_size / 2]
    else:
        gap = (
            available_width - required_width
        ) / (count + 1)

        center_positions = [
            margin + gap * (index + 1)
            + size * index + size / 2
            for index in range(count)
        ]

    elements = []

    center_y = canvas_size / 2 + y

    if center_y - size / 2 < margin or center_y + size / 2 > canvas_size - margin:
        raise ValueError("Shape exceeds canvas boundaries.")

    for index in range(count):
        center_x = center_positions[index] + x

        if center_x - size / 2 < margin or center_x + size / 2 > canvas_size - margin:
            raise ValueError("Shape exceeds canvas boundaries.")

        shape_svg = render_shape_svg(
            shape,
            angle=angle,
            size=size,
            color=color,
        )

        inner_svg = (
            shape_svg
            .split("<svg", 1)[1]
            .split(">", 1)[1]
            .rsplit("</svg>", 1)[0]
        )

        transforms = []

        if horizontal:
            transforms.append("translate(100 0) scale(-1 1)")

        if vertical:
            transforms.append("translate(0 100) scale(1 -1)")

        transform_attribute = ""

        if transforms:
            transform_attribute = (
                f'transform="{" ".join(transforms)}"'
            )

        elements.append(
            f"""
            <svg x="{center_x - size / 2}"
                 y="{center_y - size / 2}"
                 width="{size}" height="{size}"
                 viewBox="0 0 100 100">
                <g {transform_attribute}>
                    {inner_svg}
                </g>
            </svg>
            """
        )

    return f"""
    <svg xmlns="http://www.w3.org/2000/svg"
         width="{canvas_size}"
         height="{canvas_size}"
         viewBox="0 0 {canvas_size} {canvas_size}"
         role="img"
         aria-label="Combined visual shape">
        <rect width="100%" height="100%"
              rx="12" fill="#F8F9FC"/>
        {''.join(elements)}
    </svg>
    """
