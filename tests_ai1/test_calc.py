import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_scores_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95], 4),
        ([85], 3),
        ([75], 2),
        ([65], 1),
        ([55], 0),
        ([95, 85, 75, 65, 55], 2),
    ],
)
def test_gpa_calculates_grade_point_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (4.0, 20, True, 0),
    ],
)
def test_scholarship_thresholds(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 12),
        (4.01, 12),
        (3.5, -0.01),
    ],
)
def test_scholarship_rejects_values_outside_allowed_ranges(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_valid_scores(scores, expected):
    result = calc.total_score(*scores)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "scores",
    [
        (-0.01, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (0, -0.01, 0, 0, 0),
        pytest.param(
            (0, 40.01, 0, 0, 0),
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Bug in calc.total_score: spec says lab 0-40, code checks "
                    "lab > 50, so lab=40.01 returns 40.01 instead of raising "
                    "ValueError (AI1 case scores3, expectation kept per spec)."
                ),
            ),
        ),
        (0, 0, -0.01, 0, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 0, -0.01, 0),
        (0, 0, 0, 10.01, 0),
        (0, 0, 0, 0, -0.01),
        (0, 0, 0, 0, 30.01),
    ],
)
def test_total_score_rejects_values_outside_component_ranges(scores):
    with pytest.raises(ValueError):
        calc.total_score(*scores)

# --- Iteration 2 (appended AI block, see prompts/) ---
import pytest


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
    ],
)
def test_total_score_component_maxima_in_isolation(scores, expected):
    assert calc.total_score(*scores) == expected


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (59.999, "F"),  # fixed per spec (<60 -> F); AI iteration-2 said "D"
        (69.999, "D"),  # fixed per spec (60-69.99 -> D); AI iteration-2 said "C"
        (79.999, "C"),  # fixed per spec (70-79.99 -> C); AI iteration-2 said "B"
        (89.999, "B"),
    ],
)
def test_letter_grade_decimal_values_just_below_thresholds(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (0, 0, False, 0),
        (4, 0, False, 50),
        (3.8, 12, False, 70),
        (3.4, 15, False, 70),
        (3.8, 15, True, 0),
    ],
)
def test_scholarship_exact_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected
