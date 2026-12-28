

from engine.generator import generate_rotation_question
from engine.solver import solve_rotation_question
from engine.option_generator import generate_options
from engine.validator import validate_rotation_question

from engine.composite_rules import generate_visual_sequence
from renderer.svg_renderer import render_visual_state


def run_rotation_demo():
    """اجرای نمونه سؤال چرخش قبلی."""

    question = generate_rotation_question(
        start_angle=0,
        step_angle=90,
        sequence_length=4
    )

    answer = solve_rotation_question(question)

    options = generate_options(
        question=question,
        correct_answer=answer,
        seed=42
    )

    print("=" * 40)
    print("ROTATION QUESTION")
    print("=" * 40)

    print("\nQuestion sequence:")

    print(
        " -> ".join(
            f"{angle} degrees"
            for angle in question["sequence"]
        ),
        "-> ?"
    )

    print("\nAnswer options:")

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option} degrees")

    errors = validate_rotation_question(
        question=question,
        options=options,
        correct_answer=answer
    )

    if errors:
        print("\nValidation failed:")
        for error in errors:
            print("-", error)
    else:
        print("\nValidation passed!")

    print("\nCorrect answer:", answer, "degrees")


def run_composite_visual_demo():
    """تولید دنباله تصویری با چند قانون ترکیبی."""

    config = {
        "shape": {
            "start": "triangle",
            "step": 1
        },
        "color": {
            "start": "red",
            "step": 1
        },
        "rotation": {
            "start_angle": 0,
            "step_angle": 90
        },
        "count": {
            "start": 1,
            "step": 1
        },
        "size": {
            "start": 40,
            "step": 10
        }
    }

    sequence = generate_visual_sequence(
        length=4,
        config=config
    )

    print("\n" + "=" * 40)
    print("COMPOSITE VISUAL SEQUENCE")
    print("=" * 40)

    for index, state in enumerate(sequence, start=1):
        svg = render_visual_state(state)

        filename = f"visual_step_{index}.svg"

        with open(filename, "w", encoding="utf-8") as file:
            file.write(svg)

        print(f"Step {index}: {state}")
        print(f"SVG saved: {filename}")

    print("\nFour SVG images were generated successfully.")


def main():
    run_rotation_demo()
    run_composite_visual_demo()


if __name__ == "__main__":
    main()
