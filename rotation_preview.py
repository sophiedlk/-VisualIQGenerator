from pathlib import Path

from renderer.svg_renderer import render_visual_state

output_dir = Path("symmetry_previews")
output_dir.mkdir(exist_ok=True)

symmetry_cases = {
    "normal": {
        "horizontal": False,
        "vertical": False,
    },
    "horizontal": {
        "horizontal": True,
        "vertical": False,
    },
    "vertical": {
        "horizontal": False,
        "vertical": True,
    },
    "both": {
        "horizontal": True,
        "vertical": True,
    },
}

for name, symmetry in symmetry_cases.items():
    state = {
        "shape": "triangle",
        "color": "blue",
        "angle": 0,
        "size": 80,
        "count": 1,
        "x": 0,
        "y": 0,
        "symmetry": symmetry,
    }

    svg = render_visual_state(state)

    file_path = output_dir / f"{name}.svg"
    file_path.write_text(svg, encoding="utf-8")

    print(f"Created: {file_path}")
