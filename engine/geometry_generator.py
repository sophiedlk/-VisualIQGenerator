
"""Generate geometric line-sequence reasoning questions."""

import random


VALID_DIAGONALS = ("none", "ascending", "descending", "both")
DIAGONAL_CYCLE = ("none", "ascending", "both", "descending")


def _state(diagonal="none", vertical=False, horizontal=False):
    """Create a geometric figure state."""
    return {
        "diagonal": diagonal,
        "vertical": vertical,
        "horizontal": horizontal,
    }


def _validate_state(state):
    """Check whether a geometric state is valid."""
    if not isinstance(state, dict):
        raise ValueError("State must be a dictionary.")

    if set(state) != {"diagonal", "vertical", "horizontal"}:
        raise ValueError("State has an invalid structure.")

    if type(state["diagonal"]) is not str:
        raise ValueError("diagonal must be a string.")

    if state["diagonal"] not in VALID_DIAGONALS:
        raise ValueError("Invalid diagonal configuration.")

    if type(state["vertical"]) is not bool:
        raise ValueError("vertical must be a boolean.")

    if type(state["horizontal"]) is not bool:
        raise ValueError("horizontal must be a boolean.")


def _make_question(difficulty, states, rule, explanation):
    """Build the standard question dictionary."""
    if len(states) < 3:
        raise ValueError("A question needs at least three states.")

    for state in states:
        _validate_state(state)

    return {
        "family": "geometric_line_sequence",
        "rule_type": "geometry",
        "difficulty": difficulty,
        "sequence": [dict(state) for state in states[:-1]],
        "correct_answer": dict(states[-1]),
        "parameters": {
            "rule": rule,
            "initial_state": dict(states[0]),
        },
        "prompt": "کدام شکل الگو را کامل می‌کند؟",
        "explanation": explanation,
    }


def _generate_easy(rng):
    """Add one straight line at each step, then an ascending diagonal."""
    line_order = ["vertical", "horizontal"]
    rng.shuffle(line_order)

    state = _state()
    states = [dict(state)]

    for line in line_order:
        state = dict(state)
        state[line] = True
        states.append(state)

    state = dict(state)
    state["diagonal"] = "ascending"
    states.append(state)

    return _make_question(
        "easy",
        states,
        rule="add_lines_then_ascending_diagonal",
        explanation=(
            "در هر مرحله یک خط مستقیم به شکل اضافه می‌شود. "
            "پس از اضافه شدن خط عمودی و افقی، قطر صعودی نیز به شکل اضافه می‌شود."
        ),

    )


def _generate_alternating_diagonals(rng, difficulty="medium"):
    """Alternate between ascending and descending diagonals."""
    first_diagonal = rng.choice(("ascending", "descending"))
    second_diagonal = (
        "descending" if first_diagonal == "ascending" else "ascending"
    )

    states = [
        _state(diagonal=first_diagonal),
        _state(diagonal=second_diagonal),
        _state(diagonal=first_diagonal),
        _state(diagonal=second_diagonal),
    ]

    return _make_question(
        difficulty,
        states,
        rule="alternating_diagonals",
        explanation=(
            "قطر صعودی و قطر نزولی به‌صورت یکی‌درمیان تکرار می‌شوند. "
            "بنابراین شکل بعدی باید مشابه شکل دوم باشد."
        ),
    )

def _generate_alternating_straight_lines(rng, difficulty="medium"):
    """Alternate between vertical and horizontal straight lines."""

    first_line = rng.choice(("vertical", "horizontal"))
    second_line = (
        "horizontal" if first_line == "vertical" else "vertical"
    )

    def make_line_state(line):
        return _state(
            vertical=(line == "vertical"),
            horizontal=(line == "horizontal"),
        )

    states = [
        make_line_state(first_line),
        make_line_state(second_line),
        make_line_state(first_line),
        make_line_state(second_line),
    ]

    return _make_question(
        difficulty,
        states,
        rule="alternating_straight_lines",
        explanation=(
            "خط عمودی و خط افقی به‌صورت یکی‌درمیان تکرار می‌شوند. "
            "بنابراین شکل بعدی باید مشابه شکل دوم باشد."
        ),
    )
def _generate_medium(rng):
        """Cycle through the four diagonal configurations."""

        offset = rng.randrange(len(DIAGONAL_CYCLE))
        cycle = DIAGONAL_CYCLE[offset:] + DIAGONAL_CYCLE[:offset]

        states = [
            _state(diagonal=cycle[index % 4])
            for index in range(5)
        ]

        return _make_question(
            "medium",
            states,
            rule="diagonal_cycle",
            explanation=(
                "وضعیت قطرها در یک چرخه چهارمرحله‌ای به این ترتیب تغییر می‌کند: "
                "بدون قطر، قطر صعودی، هر دو قطر و قطر نزولی. "
                "نقطه شروع چرخه ممکن است متفاوت باشد، اما ترتیب تکرار ثابت است."
            ),
        )

def _generate_hard(rng):
    """Cycle diagonals while alternating straight-line states."""

    offset = rng.randrange(len(DIAGONAL_CYCLE))
    cycle = DIAGONAL_CYCLE[offset:] + DIAGONAL_CYCLE[:offset]

    straight_line_states = [
        (False, False),
        (True, False),
        (True, True),
        (False, True),
    ]

    states = []

    for index in range(5):
        vertical, horizontal = straight_line_states[index % 4]

        states.append(
            _state(
                diagonal=cycle[index % 4],
                vertical=vertical,
                horizontal=horizontal,
            )
        )

    return _make_question(
        "hard",
        states,
        rule="combined_four_state_cycle",
        explanation=(
            "وضعیت قطرها در یک چرخه چهارمرحله‌ای تکرار می‌شود. "
            "خطوط عمودی و افقی نیز در چرخه‌ای چهارمرحله‌ای تغییر می‌کنند. "
            "برای پیدا کردن شکل بعدی، باید مرحله بعدی هر دو چرخه را هم‌زمان در نظر گرفت."
        ),
    )


def generate_geometry_question(difficulty="easy", seed=None):
    """Generate a geometric line-sequence question."""
    if difficulty not in ("easy", "medium", "hard"):
        raise ValueError(
            "difficulty must be 'easy', 'medium', or 'hard'."
        )

    rng = random.Random(seed)

    if difficulty == "medium":
        # Choose between three different medium-level patterns.
        generator = rng.choice((
            _generate_medium,
            _generate_alternating_diagonals,
            _generate_alternating_straight_lines,
        ))
    else:
        generators = {
            "easy": _generate_easy,
            "hard": _generate_hard,
        }
        generator = generators[difficulty]

    return generator(rng)
