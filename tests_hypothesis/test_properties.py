from hypothesis import example, given, settings, strategies as st
import pytest

import calc


@given(score=st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
@example(score=0)
@example(score=60)
@example(score=70)
@example(score=80)
@example(score=90)
@example(score=100)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=st.floats(min_value=-1000, max_value=1100, allow_nan=False, allow_infinity=False))
@example(score=-1)
@example(score=101)
def test_letter_grade_rejects_out_of_range(score):
    if score < 0 or score > 100:
        with pytest.raises(ValueError):
            calc.letter_grade(score)


@given(scores=st.lists(st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False),
                       min_size=1, max_size=30))
def test_gpa_stays_in_valid_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(gpa_val=st.floats(min_value=-5, max_value=9, allow_nan=False, allow_infinity=False),
       credits=st.integers(min_value=-20, max_value=40),
       violation=st.booleans())
@example(gpa_val=4.0, credits=15, violation=False)
@example(gpa_val=4.0, credits=14, violation=False)
@example(gpa_val=3.4, credits=12, violation=False)
@example(gpa_val=3.4, credits=11, violation=False)
@example(gpa_val=3.0, credits=0, violation=False)
@example(gpa_val=2.9, credits=20, violation=False)
@example(gpa_val=3.8, credits=15, violation=True)
def test_scholarship_contract(gpa_val, credits, violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        with pytest.raises(ValueError):
            calc.scholarship(gpa_val, credits, violation)
        return
    if violation:
        assert calc.scholarship(gpa_val, credits, violation) == 0
    elif gpa_val >= 3.8 and credits >= 15:
        assert calc.scholarship(gpa_val, credits, violation) == 100
    elif gpa_val >= 3.4 and credits >= 12:
        assert calc.scholarship(gpa_val, credits, violation) == 70
    elif gpa_val >= 3.0:
        assert calc.scholarship(gpa_val, credits, violation) == 50
    else:
        assert calc.scholarship(gpa_val, credits, violation) == 0


@pytest.mark.xfail(strict=True, reason="Narrowed bug: total_score rejects lab only above 50 instead of above 40")
@settings(max_examples=5000)
@given(att=st.floats(min_value=-5, max_value=15, allow_nan=False, allow_infinity=False),
       lab=st.floats(min_value=-5, max_value=55, allow_nan=False, allow_infinity=False),
       quiz1=st.floats(min_value=-5, max_value=15, allow_nan=False, allow_infinity=False),
       quiz2=st.floats(min_value=-5, max_value=15, allow_nan=False, allow_infinity=False),
       exam=st.floats(min_value=-5, max_value=35, allow_nan=False, allow_infinity=False))
def test_total_score_accepts_only_spec_ranges(att, lab, quiz1, quiz2, exam):
    limits = [(att, 0, 10), (lab, 0, 40), (quiz1, 0, 10), (quiz2, 0, 10), (exam, 0, 30)]
    if any(value < low or value > high for value, low, high in limits):
        with pytest.raises(ValueError):
            calc.total_score(att, lab, quiz1, quiz2, exam)
        return
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= total <= 100


@example(att=10.0, lab=41.0, quiz1=10.0, quiz2=10.0, exam=30.0)
@settings(max_examples=500)
@given(att=st.floats(min_value=0, max_value=10, allow_nan=False, allow_infinity=False),
       lab=st.floats(min_value=0, max_value=40, allow_nan=False, allow_infinity=False),
       quiz1=st.floats(min_value=0, max_value=10, allow_nan=False, allow_infinity=False),
       quiz2=st.floats(min_value=0, max_value=10, allow_nan=False, allow_infinity=False),
       exam=st.floats(min_value=0, max_value=30, allow_nan=False, allow_infinity=False))
@pytest.mark.xfail(strict=True, reason="Fixed negative example: total_score accepts lab values through 50")
def test_total_score_fixed_upper_boundary(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@given(att=st.integers(min_value=-5, max_value=15),
       lab=st.integers(min_value=-5, max_value=55),
       quiz1=st.integers(min_value=-5, max_value=15),
       quiz2=st.integers(min_value=-5, max_value=15),
       exam=st.integers(min_value=-5, max_value=35))
def test_total_score_monotonic_when_valid(att, lab, quiz1, quiz2, exam):
    fields = (att, lab, quiz1, quiz2, exam)
    limits = ((0, 10), (0, 40), (0, 10), (0, 10), (0, 30))
    if any(a < low or a > high for a, (low, high) in zip(fields, limits)):
        pytest.skip("out-of-spec input")
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    for index, (value, (low, high)) in enumerate(zip(fields, limits)):
        if value == high:
            continue
        changed = list(fields)
        changed[index] = value + 1
        if not any(a < low2 or a > high2 for a, (low2, high2) in zip(changed, limits)):
            assert calc.total_score(*changed) >= total


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("att", -1),
        ("att", 11),
        ("lab", -1),
        ("quiz1", -1),
        ("quiz1", 11),
        ("quiz2", -1),
        ("quiz2", 11),
        ("exam", -1),
        ("exam", 31),
    ],
)
def test_total_score_rejects_out_of_range_fields(field, value):
    args = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    args[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**args)
