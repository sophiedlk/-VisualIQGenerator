
from engine.geometry_generator import generate_geometry_question
from engine.geometry_solver import solve_geometry_sequence
from engine.geometry_option_generator import generate_geometry_options
from engine.geometry_validator import validate_geometry_question
from renderer.geometry_renderer import render_geometry_svg


def main():
    question = generate_geometry_question(
        difficulty="hard",
        seed=42,
    )

    solution = solve_geometry_sequence(question["sequence"])

    if not solution["success"]:
        raise RuntimeError(solution["error"])

    options = generate_geometry_options(
        question["correct_answer"],
        seed=42,
    )

    errors = validate_geometry_question(question, options)

    print("=" * 45)
    print("GEOMETRIC IQ QUESTION")
    print("=" * 45)
    print("\nDifficulty:", question["difficulty"])
    print("Rule:", solution["rule"])
    print("Prompt:", question["prompt"])

    print("\nQuestion figures:")
    for index, state in enumerate(question["sequence"], start=1):
        svg = render_geometry_svg(**state)
        print(f"Figure {index}: SVG generated ({len(svg)} characters)")

    print("\nAnswer options:")
    for index, option in enumerate(options["options"], start=1):
        svg = render_geometry_svg(**option)
        print(f"Option {index}: SVG generated ({len(svg)} characters)")

    print("\nSolver answer:", solution["answer"])
    print("Expected answer:", question["correct_answer"])
    print("Answer matches:", solution["answer"] == question["correct_answer"])

    if errors:
        print("\nValidation errors:")
        for error in errors:
            print("-", error)
    else:
        print("\nValidation passed!")

    print("=" * 45)


if __name__ == "__main__":
    main()
