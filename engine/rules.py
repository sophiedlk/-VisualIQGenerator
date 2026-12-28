import math
"""قواعد پایه برای تولید سؤال‌های هوش تصویری."""

SHAPES = (
    "triangle",
    "circle",
    "square",
    "diamond",
    "star",
    "hexagon",
)

COLORS = (
    "red",
    "blue",
    "green",
    "yellow",
    "purple",
    "orange",
)


def _validate_index(index):
    """بررسی معتبر بودن شماره مرحله."""
    if type(index) is not int or index < 0:
        raise ValueError("index must be a non-negative integer")


class RotationRule:
    """قانون چرخش با زاویه شروع و میزان چرخش ثابت."""

    def __init__(self, start_angle, step_angle):
        if type(start_angle) is not int:
            raise ValueError("start_angle must be an integer")

        if type(step_angle) is not int:
            raise ValueError("step_angle must be an integer")

        self.start_angle = start_angle % 360
        self.step_angle = step_angle % 360

    def angle_at(self, step_number):
        _validate_index(step_number)

        return (
            self.start_angle + step_number * self.step_angle
        ) % 360


def rotate_angle(start_angle, step_angle, step_number):
    """محاسبه زاویه با استفاده از قانون چرخش."""
    rule = RotationRule(start_angle, step_angle)
    return rule.angle_at(step_number)


def count_at(start_count, step, index, maximum=6):
    """محاسبه تعداد شکل‌ها با افزایش یا کاهش چرخه‌ای."""

    if type(maximum) is not int or maximum < 1:
        raise ValueError("maximum must be a positive integer")

    if type(start_count) is not int or not 1 <= start_count <= maximum:
        raise ValueError("start_count must be within the allowed range")

    if type(step) is not int:
        raise ValueError("step must be an integer")

    _validate_index(index)

    return ((start_count - 1 + step * index) % maximum) + 1


def next_shape(shape):
    """شکل بعدی در ترتیب تعریف‌شده را برمی‌گرداند."""

    if shape not in SHAPES:
        raise ValueError(f"Unknown shape: {shape}")

    index = SHAPES.index(shape)
    return SHAPES[(index + 1) % len(SHAPES)]


def shape_at(start_shape, step, index):
    """شکل را با حرکت چرخه‌ای در فهرست شکل‌ها محاسبه می‌کند."""

    if start_shape not in SHAPES:
        raise ValueError(f"Unknown shape: {start_shape}")

    if type(step) is not int:
        raise ValueError("step must be an integer")

    _validate_index(index)

    start_index = SHAPES.index(start_shape)
    return SHAPES[(start_index + step * index) % len(SHAPES)]


def color_at(start_color, step, index):
    """رنگ را با حرکت چرخه‌ای در فهرست رنگ‌ها محاسبه می‌کند."""

    if start_color not in COLORS:
        raise ValueError(f"Unknown color: {start_color}")

    if type(step) is not int:
        raise ValueError("step must be an integer")

    _validate_index(index)

    start_index = COLORS.index(start_color)
    return COLORS[(start_index + step * index) % len(COLORS)]


def size_at(start_size, step, index, minimum=20, maximum=120):
    """محاسبه اندازه شکل در هر مرحله."""

    numeric_types = (int, float)

    if type(start_size) not in numeric_types:
        raise ValueError("start_size must be numeric")

    if type(step) not in numeric_types:
        raise ValueError("step must be numeric")

    if type(minimum) not in numeric_types:
        raise ValueError("minimum must be numeric")

    if type(maximum) not in numeric_types:
        raise ValueError("maximum must be numeric")

    if minimum >= maximum:
        raise ValueError("minimum must be smaller than maximum")

    if not minimum <= start_size <= maximum:
        raise ValueError("start_size is outside the allowed range")

    _validate_index(index)

    result = start_size + step * index

    if not minimum <= result <= maximum:
        raise ValueError("Calculated size is outside the allowed range")

    return result


def position_at(
    start_x,
    start_y,
    step_x,
    step_y,
    index,
):
    """محاسبه موقعیت افقی و عمودی شکل در هر مرحله."""

    values = (start_x, start_y, step_x, step_y)

    if any(type(value) not in (int, float) for value in values):
        raise ValueError("Position values must be numeric")

    if any(not math.isfinite(value) for value in values):
        raise ValueError("Position values must be finite")

    _validate_index(index)

    x = start_x + step_x * index
    y = start_y + step_y * index

    if not math.isfinite(x) or not math.isfinite(y):
        raise ValueError("Calculated position must be finite")

    return x, y

def symmetry_at(
    index,
    flip_horizontal_every=0,
    flip_vertical_every=0,
):
    """وضعیت تقارن افقی و عمودی را در هر مرحله تعیین می‌کند."""

    _validate_index(index)

    if type(flip_horizontal_every) is not int:
        raise ValueError("Horizontal interval must be an integer")

    if type(flip_vertical_every) is not int:
        raise ValueError("Vertical interval must be an integer")

    if flip_horizontal_every < 0 or flip_vertical_every < 0:
        raise ValueError("Symmetry intervals cannot be negative")

    horizontal = (
        flip_horizontal_every > 0
        and (index + 1) % flip_horizontal_every == 0
    )

    vertical = (
        flip_vertical_every > 0
        and (index + 1) % flip_vertical_every == 0
    )

    return {
        "horizontal": horizontal,
        "vertical": vertical,
    }


def arithmetic_at(start, step, index):
    """محاسبه جمله دنباله حسابی."""

    if type(start) is not int or type(step) is not int:
        raise ValueError("start and step must be integers")

    _validate_index(index)

    return start + step * index


def geometric_at(start, ratio, index):
    """محاسبه جمله دنباله هندسی."""

    if type(start) is not int or type(ratio) is not int:
        raise ValueError("start and ratio must be integers")

    _validate_index(index)

    return start * (ratio ** index)


def increasing_difference_at(
    start,
    first_difference,
    index,
    difference_increment=1,
):
    """محاسبه جمله دنباله با اختلاف‌های افزایشی."""

    values = (start, first_difference, difference_increment)

    if any(type(value) is not int for value in values):
        raise ValueError("All sequence parameters must be integers")

    _validate_index(index)

    return (
        start
        + index * first_difference
        + difference_increment * index * (index - 1) // 2
    )
