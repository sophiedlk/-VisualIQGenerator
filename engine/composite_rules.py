
"""موتور ترکیب چند قانون برای تولید سؤال‌های هوش تصویری."""

from engine.rules import (
    rotate_angle,
    count_at,
    shape_at,
    color_at,
    size_at,
    position_at,
    symmetry_at,
)


RULES = {
    "shape": {
        "required": {"start", "step"},
        "optional": set(),
    },
    "color": {
        "required": {"start", "step"},
        "optional": set(),
    },
    "rotation": {
        "required": {"start_angle", "step_angle"},
        "optional": set(),
    },
    "count": {
        "required": {"start", "step"},
        "optional": {"maximum"},
    },
    "size": {
        "required": {"start", "step"},
        "optional": {"minimum", "maximum"},
    },
    "position": {
        "required": {"start_x", "start_y", "step_x", "step_y"},
        "optional": set(),
    },
    "symmetry": {
        "required": set(),
        "optional": {"horizontal_every", "vertical_every"},
    },
}

def _validate_config(config):
    """ساختار تنظیمات و پارامترهای قوانین را بررسی می‌کند."""

    if not isinstance(config, dict):
        raise ValueError("config must be a dictionary")

    if not config:
        raise ValueError("config must contain at least one rule")

    unknown_rules = set(config) - set(RULES)

    if unknown_rules:
        raise ValueError(f"Unknown rules: {unknown_rules}")

    for rule_name, parameters in config.items():

        if not isinstance(parameters, dict):
            raise ValueError(
                f"{rule_name} parameters must be a dictionary"
            )

        required = RULES[rule_name]["required"]
        optional = RULES[rule_name]["optional"]

        parameter_names = set(parameters)

        missing = required - parameter_names

        if missing:
            raise ValueError(
                f"Missing parameters for {rule_name}: {missing}"
            )

        unexpected = parameter_names - required - optional

        if unexpected:
            raise ValueError(
                f"Unexpected parameters for {rule_name}: {unexpected}"
            )

def build_visual_state(index, config):
    """وضعیت کامل شکل را در یک مرحله محاسبه می‌کند."""

    if type(index) is not int or index < 0:
        raise ValueError("index must be a non-negative integer")

    _validate_config(config)

    state = {}

    if "shape" in config:
        rule = config["shape"]
        state["shape"] = shape_at(
            rule["start"], rule["step"], index
        )

    if "color" in config:
        rule = config["color"]
        state["color"] = color_at(
            rule["start"], rule["step"], index
        )

    if "rotation" in config:
        rule = config["rotation"]
        state["angle"] = rotate_angle(
            rule["start_angle"], rule["step_angle"], index
        )

    if "count" in config:
        rule = config["count"]
        state["count"] = count_at(
            rule["start"],
            rule["step"],
            index,
            rule.get("maximum", 6),
        )

    if "size" in config:
        rule = config["size"]
        state["size"] = size_at(
            rule["start"],
            rule["step"],
            index,
            rule.get("minimum", 20),
            rule.get("maximum", 120),
        )

    if "position" in config:
        rule = config["position"]
        x, y = position_at(
            rule["start_x"],
            rule["start_y"],
            rule["step_x"],
            rule["step_y"],
            index,
        )
        state["x"] = x
        state["y"] = y

    if "symmetry" in config:
        rule = config["symmetry"]
        state["symmetry"] = symmetry_at(
            index,
            rule.get("horizontal_every", 0),
            rule.get("vertical_every", 0),
        )

    return state


def generate_visual_sequence(length, config):
    """یک دنباله از وضعیت‌های تصویری تولید می‌کند."""

    if type(length) is not int or length < 1:
        raise ValueError("length must be a positive integer")

    _validate_config(config)

    return [
        build_visual_state(index, config)
        for index in range(length)
    ]
