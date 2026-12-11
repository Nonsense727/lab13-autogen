"""Lab 13, section B -- Hypothesis property-based tests for calc.py.

Oracle is the specification in the calc.py docstring:
  letter_grade: 90-100 A, 80-89.99 B, 70-79.99 C, 60-69.99 D, 0-59.99 F
  gpa: mean of points (A=4..F=0), empty list -> ValueError
  scholarship: violation -> 0; gpa>=3.8 & credits>=15 -> 100;
               gpa>=3.4 & credits>=12 -> 70; gpa>=3.0 -> 50; else 0
  total_score: att 0-10, lab 0-40, each quiz 0-10, exam 0-30;
               outside -> ValueError; valid total is the sum, in 0..100

Property types used: output-set, monotonic, invariant/range,
metamorphic (reversal), and error-contract.
"""

import pytest
from hypothesis import assume, example, given, strategies as st

import calc

GRADE_RANK = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

score_valid = st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False)


# --- letter_grade -------------------------------------------------------

@given(score=score_valid)
def test_letter_grade_in_valid_set(score):
    # Type: output set.
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=score_valid)
def test_letter_grade_follows_spec_bands(score):
    # Type: invariant (independent re-statement of the spec bands).
    if score >= 90:
        expected = "A"
    elif score >= 80:
        expected = "B"
    elif score >= 70:
        expected = "C"
    elif score >= 60:
        expected = "D"
    else:
        expected = "F"
    assert calc.letter_grade(score) == expected


@given(a=score_valid, b=score_valid)
def test_letter_grade_monotonic(a, b):
    # Type: monotonic -- a higher score never gets a lower grade.
    assume(a <= b)
    assert GRADE_RANK[calc.letter_grade(a)] <= GRADE_RANK[calc.letter_grade(b)]


@given(
    score=st.one_of(
        st.floats(min_value=-100, max_value=-0.1, allow_nan=False, allow_infinity=False),
        st.floats(min_value=100.1, max_value=200, allow_nan=False, allow_infinity=False),
    )
)
def test_letter_grade_out_of_range_raises(score):
    # Type: error contract.
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# --- gpa ----------------------------------------------------------------

@given(scores=st.lists(score_valid, min_size=1, max_size=6))
def test_gpa_within_0_4(scores):
    # Type: range invariant.
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(score_valid, min_size=1, max_size=6))
def test_gpa_reversal_metamorphic(scores):
    # Type: metamorphic -- reversing the list must not change its mean.
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


def test_gpa_empty_raises():
    # Type: error contract (fixed edge case).
    with pytest.raises(ValueError):
        calc.gpa([])


# --- scholarship --------------------------------------------------------

valid_gpa = st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False)
valid_credits = st.integers(min_value=0, max_value=40)


@given(gpa_val=valid_gpa, credits=valid_credits)
def test_scholarship_violation_is_zero(gpa_val, credits):
    # Type: invariant.
    assert calc.scholarship(gpa_val, credits, True) == 0


@given(gpa_val=valid_gpa, credits=valid_credits)
def test_scholarship_follows_spec_when_valid(gpa_val, credits):
    # Type: invariant (independent re-statement of the spec tiers).
    if gpa_val >= 3.8 and credits >= 15:
        expected = 100
    elif gpa_val >= 3.4 and credits >= 12:
        expected = 70
    elif gpa_val >= 3.0:
        expected = 50
    else:
        expected = 0
    assert calc.scholarship(gpa_val, credits, False) == expected


@given(gpa_low=valid_gpa, gpa_high=valid_gpa, credits=valid_credits)
def test_scholarship_monotonic_in_gpa(gpa_low, gpa_high, credits):
    # Type: monotonic.
    assume(gpa_low <= gpa_high)
    assert calc.scholarship(gpa_low, credits, False) <= calc.scholarship(
        gpa_high, credits, False
    )


@given(
    case=st.one_of(
        st.tuples(
            st.floats(min_value=-2, max_value=-0.1, allow_nan=False, allow_infinity=False),
            valid_credits,
        ),
        st.tuples(
            st.floats(min_value=4.1, max_value=6, allow_nan=False, allow_infinity=False),
            valid_credits,
        ),
        st.tuples(valid_gpa, st.integers(min_value=-20, max_value=-1)),
    )
)
def test_scholarship_error_contract(case):
    # Type: error contract -- one input is bad, the others are valid.
    gpa_val, credits = case
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# --- total_score --------------------------------------------------------
# Error contracts: ONE field is generated outside its spec range (below
# the minimum OR above the maximum) while every other field is generated
# INSIDE its spec range. Valid ranges from the spec:
#   att 0-10, lab 0-40, quiz1 0-10, quiz2 0-10, exam 0-30.

att_ok = st.integers(min_value=0, max_value=10)
lab_ok = st.integers(min_value=0, max_value=40)
quiz_ok = st.integers(min_value=0, max_value=10)
exam_ok = st.integers(min_value=0, max_value=30)


@given(att=att_ok, lab=lab_ok, quiz1=quiz_ok, quiz2=quiz_ok, exam=exam_ok)
def test_total_score_valid_inputs_sum_and_range(att, lab, quiz1, quiz2, exam):
    # Type: range invariant (+ the sum itself is the oracle).
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert total == att + lab + quiz1 + quiz2 + exam
    assert 0 <= total <= 100


@given(
    att_bad=st.one_of(st.integers(-20, -1), st.integers(11, 50)),
    lab=lab_ok, quiz1=quiz_ok, quiz2=quiz_ok, exam=exam_ok,
)
def test_total_score_att_error_contract(att_bad, lab, quiz1, quiz2, exam):
    # Type: error contract, att field.
    with pytest.raises(ValueError):
        calc.total_score(att_bad, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Bug in calc.total_score: spec says lab 0-40, code checks lab > 50, "
        "so lab=41 (att=0, quiz1=0, quiz2=0, exam=0) returns 41 instead of "
        "raising ValueError. Found by Hypothesis, shrunk to lab_bad=41."
    ),
)
@given(
    att=att_ok,
    lab_bad=st.one_of(st.integers(-20, -1), st.integers(41, 100)),
    quiz1=quiz_ok, quiz2=quiz_ok, exam=exam_ok,
)
@example(att=0, lab_bad=41, quiz1=0, quiz2=0, exam=0)
def test_total_score_lab_error_contract(att, lab_bad, quiz1, quiz2, exam):
    # Type: error contract, lab field.
    with pytest.raises(ValueError):
        calc.total_score(att, lab_bad, quiz1, quiz2, exam)


@given(
    att=att_ok, lab=lab_ok,
    quiz1_bad=st.one_of(st.integers(-20, -1), st.integers(11, 50)),
    quiz2=quiz_ok, exam=exam_ok,
)
def test_total_score_quiz1_error_contract(att, lab, quiz1_bad, quiz2, exam):
    # Type: error contract, quiz1 field.
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1_bad, quiz2, exam)


@given(
    att=att_ok, lab=lab_ok, quiz1=quiz_ok,
    quiz2_bad=st.one_of(st.integers(-20, -1), st.integers(11, 50)),
    exam=exam_ok,
)
def test_total_score_quiz2_error_contract(att, lab, quiz1, quiz2_bad, exam):
    # Type: error contract, quiz2 field.
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2_bad, exam)


@given(
    att=att_ok, lab=lab_ok, quiz1=quiz_ok, quiz2=quiz_ok,
    exam_bad=st.one_of(st.integers(-20, -1), st.integers(31, 80)),
)
def test_total_score_exam_error_contract(att, lab, quiz1, quiz2, exam_bad):
    # Type: error contract, exam field.
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam_bad)
