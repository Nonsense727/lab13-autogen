import pytest
from calc import letter_grade, gpa, scholarship, total_score

"""
Test suite for calc module.

Specification:
- letter_grade(score): returns A (90-100), B (80-89.99), C (70-79.99), D (60-69.99), F (0-59.99). Raises ValueError if score not in [0,100].
- gpa(scores): computes average grade points (A=4, B=3, C=2, D=1, F=0). Raises ValueError if scores list empty.
- scholarship(gpa_val, credits, has_violation): returns 0 if violation; else 100 if gpa>=3.8 and credits>=15; 70 if gpa>=3.4 and credits>=12; 50 if gpa>=3.0; otherwise 0. Raises ValueError if gpa not in [0,4] or credits<0.
- total_score(att, lab, quiz1, quiz2, exam): sums components; att∈[0,10], lab∈[0,40], each quiz∈[0,10], exam∈[0,30]. Raises ValueError for out-of-range values.
"""

@pytest.mark.parametrize("score,expected", [
    (90, "A"),
    (95, "A"),
    (89.99, "B"),
    (80, "B"),
    (79.99, "C"),
    (70, "C"),
    (69.99, "D"),
    (60, "D"),
    (59.99, "F"),
    (0, "F"),
])
def test_letter_grade(score, expected):
    assert letter_grade(score) == expected

def test_letter_grade_invalid():
    with pytest.raises(ValueError):
        letter_grade(-1)
    with pytest.raises(ValueError):
        letter_grade(101)

@pytest.mark.parametrize("scores,expected", [
    ([95,85,75], 3.0),  # A,B,C -> (4+3+2)/3 = 3 (fixed: numeric scores, not letters)
    ([95,90], 4.0),      # A,A
    ([50,40,30,20], 0.0),  # F,F,F,F
    ([65,75,85,95], 2.5),  # D,C,B,A -> (1+2+3+4)/4 = 2.5
])
def test_gpa(scores, expected):
    assert gpa(scores) == expected

def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])

@pytest.mark.parametrize("gpa_val,credits,violation,expected", [
    (3.8, 15, False, 100),
    (3.8, 14, False, 70),  # fixed: gpa>=3.4 and credits>=12 -> 70 per spec
    (3.5, 12, False, 70),
    (3.5, 11, False, 50),  # fixed: gpa>=3.0 -> 50 per spec
    (3.2, 10, False, 50),
    (2.9, 5, False, 0),
    (3.8, 15, True, 0),
    (4.0, 0, False, 50),  # fixed: gpa>=3.0 -> 50 per spec
])
def test_scholarship(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected

def test_scholarship_invalid_gpa():
    with pytest.raises(ValueError):
        scholarship(-0.5, 10, False)
    with pytest.raises(ValueError):
        scholarship(4.5, 10, False)

def test_scholarship_invalid_credits():
    with pytest.raises(ValueError):
        scholarship(3.0, -1, False)

@pytest.mark.parametrize("att,lab,quiz1,quiz2,exam,expected", [
    (0, 0, 0, 0, 0, 0),
    (10, 40, 10, 10, 30, 100),
    (5, 20, 5, 5, 15, 50),
    (2, 10, 8, 9, 20, 49),
])
def test_total_score(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == expected

def test_total_score_invalid_att():
    with pytest.raises(ValueError):
        total_score(-1, 0, 0, 0, 0)

def test_total_score_invalid_lab():
    with pytest.raises(ValueError):
        total_score(0, -5, 0, 0, 0)

def test_total_score_invalid_quizzes():
    with pytest.raises(ValueError):
        total_score(0, 0, -1, 0, 0)
    with pytest.raises(ValueError):
        total_score(0, 0, 0, 11, 0)

def test_total_score_invalid_exam():
    with pytest.raises(ValueError):
        total_score(0, 0, 0, 0, -1)
    with pytest.raises(ValueError):
        total_score(0, 0, 0, 0, 31)

# --- Iteration 2 (appended AI block, see prompts/) ---
@pytest.mark.parametrize("att,lab,quiz1,quiz2,exam,exc", [
    (11, 0, 0, 0, 0, ValueError),
    pytest.param(
        0, 41, 0, 0, 0, ValueError,
        marks=pytest.mark.xfail(
            strict=True,
            reason=(
                "Bug in calc.total_score: spec says lab 0-40, code checks "
                "lab > 50, so lab=41 returns 41 instead of raising "
                "ValueError (AI2 iteration-2 above-max case, kept per spec)."
            ),
        ),
    ),
    (0, 0, 11, 0, 0, ValueError),
    (0, 0, 0, 11, 0, ValueError),
    (0, 0, 0, 0, 31, ValueError),
])
def test_total_score_invalid_above_max(att, lab, quiz1, quiz2, exam, exc):
    if exc is ValueError:
        with pytest.raises(ValueError):
            total_score(att, lab, quiz1, quiz2, exam)
    else:
        assert total_score(att, lab, quiz1, quiz2, exam) == exc


@pytest.mark.parametrize("att,lab,quiz1,quiz2,exam,expected", [
    (10, 0, 0, 0, 0, 10),
    (0, 40, 0, 0, 0, 40),
    (0, 0, 10, 0, 0, 10),
    (0, 0, 0, 10, 0, 10),
    (0, 0, 0, 0, 30, 30),
])
def test_total_score_max_cases(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == expected
