
import pytest

from engine.rules import (
    rotate_angle,
    count_at,
    next_shape,
    shape_at,
    color_at,
    size_at,
    position_at,
    symmetry_at,
    arithmetic_at,
    geometric_at,
    increasing_difference_at,
)


# =========================
# 1. Rotation tests
# =========================

def test_first_step():
    assert rotate_angle(0, 90, 1) == 90


def test_half_rotation():
    assert rotate_angle(0, 90, 2) == 180


def test_full_rotation():
    assert rotate_angle(0, 90, 4) == 0


def test_custom_start_angle():
    assert rotate_angle(45, 90, 1) == 135


def test_rotation_negative_angle():
    assert rotate_angle(-90, 90, 1) == 0


def test_rotation_rejects_invalid_index():
    with pytest.raises(ValueError):
        rotate_angle(0, 90, -1)


# =========================
# 2. Count tests
# =========================

def test_count_increases():
    assert count_at(1, 1, 2) == 3


def test_count_wraps_around():
    assert count_at(5, 1, 2) == 1


def test_count_decreases():
    assert count_at(4, -1, 2) == 2


def test_count_rejects_invalid_maximum():
    with pytest.raises(ValueError):
        count_at(1, 1, 0, maximum=0)


# =========================
# 3. Shape tests
# =========================

def test_next_shape():
    assert next_shape("triangle") == "circle"


def test_shape_cycle():
    assert shape_at("triangle", 1, 3) == "diamond"


def test_shape_cycle_wraps_around():
    assert shape_at("hexagon", 1, 1) == "triangle"


def test_shape_cycle_with_negative_step():
    assert shape_at("triangle", -1, 1) == "hexagon"


def test_unknown_shape_is_rejected():
    with pytest.raises(ValueError):
        shape_at("unknown", 1, 0)


# =========================
# 4. Color tests
# =========================

def test_color_cycle():
    assert color_at("red", 1, 2) == "green"


def test_color_cycle_wraps_around():
    assert color_at("orange", 1, 1) == "red"


def test_color_cycle_with_negative_step():
    assert color_at("red", -1, 1) == "orange"


def test_unknown_color_is_rejected():
    with pytest.raises(ValueError):
        color_at("pink", 1, 0)


# =========================
# 5. Size tests
# =========================

def test_size_increases():
    assert size_at(40, 10, 2) == 60


def test_size_decreases():
    assert size_at(80, -10, 2) == 60


def test_size_rejects_out_of_range_result():
    with pytest.raises(ValueError):
        size_at(120, 10, 1)
        def test_size_rejects_invalid_start_size():
            with pytest.raises(ValueError):
                size_at(150, 0, 0)


        def test_size_rejects_invalid_minimum_and_maximum():
            with pytest.raises(ValueError):
                size_at(50, 5, 1, minimum=100, maximum=20)


        def test_size_rejects_non_numeric_bounds():
            with pytest.raises(ValueError):
                size_at(50, 5, 1, minimum="20", maximum=120)

# =========================
# 6. Position tests
# =========================

def test_position_moves_right():
    assert position_at(10, 20, 5, 0, 2) == (20, 20)


def test_position_moves_down():
    assert position_at(10, 20, 0, 5, 2) == (10, 30)


def test_position_moves_diagonally():
    assert position_at(0, 0, 5, 5, 3) == (15, 15)


# =========================
# 7. Symmetry tests
# =========================

def test_horizontal_symmetry():
    assert symmetry_at(1, flip_horizontal_every=2) == {
        "horizontal": True,
        "vertical": False,
    }


def test_vertical_symmetry():
    assert symmetry_at(2, flip_vertical_every=3) == {
        "horizontal": False,
        "vertical": True,
    }


def test_both_symmetries():
    assert symmetry_at(
        1,
        flip_horizontal_every=2,
        flip_vertical_every=2,
    ) == {
        "horizontal": True,
        "vertical": True,
    }


def test_symmetry_disabled():
    assert symmetry_at(3) == {
        "horizontal": False,
        "vertical": False,
    }


def test_symmetry_rejects_negative_interval():
    with pytest.raises(ValueError):
        symmetry_at(0, flip_horizontal_every=-1)


# =========================
# 8. Number sequence tests
# =========================

def test_arithmetic_sequence():
    assert arithmetic_at(2, 3, 4) == 14


def test_geometric_sequence():
    assert geometric_at(2, 3, 3) == 54


def test_increasing_difference_sequence():
    assert increasing_difference_at(2, 3, 3) == 14


def test_increasing_difference_with_custom_increment():
    assert increasing_difference_at(2, 3, 3, 2) == 17


# =========================
# 9. Common validation tests
# =========================

@pytest.mark.parametrize("index", [-1, 1.5, "2", True])
def test_rules_reject_invalid_index(index):
    with pytest.raises(ValueError):
        shape_at("triangle", 1, index)


def test_rotation_rejects_non_integer_angle():
    with pytest.raises(ValueError):
        rotate_angle(0, 90.5, 1)


# =========================
# Run tests directly
# =========================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

def test_size_rejects_invalid_start_size():
    with pytest.raises(ValueError):
        size_at(150, 0, 0)


def test_size_rejects_invalid_minimum_and_maximum():
    with pytest.raises(ValueError):
        size_at(50, 5, 1, minimum=100, maximum=20)


def test_size_rejects_non_numeric_bounds():
    with pytest.raises(ValueError):
        size_at(50, 5, 1, minimum="20", maximum=120)

def test_arithmetic_rejects_float_parameters():
    with pytest.raises(ValueError):
        arithmetic_at(2.5, 3, 2)


def test_geometric_rejects_float_parameters():
    with pytest.raises(ValueError):
        geometric_at(2, 1.5, 3)


def test_increasing_difference_rejects_float_parameters():
    with pytest.raises(ValueError):
        increasing_difference_at(2, 3, 2, 0.5)


def test_arithmetic_rejects_boolean_parameters():
    with pytest.raises(ValueError):
        arithmetic_at(True, 3, 2)

@pytest.mark.parametrize(
    "values",
    [
        (float("nan"), 0, 1, 1, 1),
        (0, float("inf"), 1, 1, 1),
        (0, 0, float("-inf"), 1, 1),
        (0, 0, 1, float("nan"), 1),
    ],
)
def test_position_rejects_non_finite_values(values):
    with pytest.raises(ValueError):
        position_at(*values)
