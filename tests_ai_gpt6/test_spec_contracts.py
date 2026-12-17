import pytest
import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [(0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"),
     (70, "C"), (79.99, "C"), (80, "B"), (89.99, "B"),
     (90, "A"), (100, "A")],
)
def test_letter_grade_partition_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_average_and_empty_contract():
    assert calc.gpa([95, 85, 75, 65, 55]) == pytest.approx(2.0)
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_rejects_invalid_member():
    with pytest.raises(ValueError):
        calc.gpa([90, 101])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [(3.8, 15, False, 100), (3.4, 12, False, 70),
     (3.0, 1, False, 50), (2.99, 20, False, 0),
     (4.0, 20, True, 0)],
)
def test_scholarship_decision_boundaries(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"), [(-0.01, 15), (4.01, 15), (3.5, -1)],
)
def test_scholarship_rejects_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_total_score_valid_minimum_and_maximum():
    assert calc.total_score(0, 0, 0, 0, 0) == 0
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    ("field", "value"),
    [("att", -0.01), ("att", 10.01), ("lab", -0.01),
     ("quiz1", -0.01), ("quiz1", 10.01), ("quiz2", -0.01),
     ("quiz2", 10.01), ("exam", -0.01), ("exam", 30.01)],
)
def test_total_score_rejects_each_invalid_component(field, value):
    values = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    values[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**values)


@pytest.mark.parametrize(
    "lab",
    [
        pytest.param(41, marks=pytest.mark.xfail(
            strict=True, reason="Spec says lab maximum is 40; current calc.py accepts 41"
        )),
        pytest.param(50, marks=pytest.mark.xfail(
            strict=True, reason="Spec says lab maximum is 40; current calc.py accepts 50"
        )),
    ],
)
def test_total_score_rejects_lab_above_specification(lab):
    with pytest.raises(ValueError):
        calc.total_score(10, lab, 10, 10, 30)
