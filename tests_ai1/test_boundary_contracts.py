import pytest
import calc


@pytest.mark.parametrize("score", [-0.01, 100.01, -100, 101])
def test_letter_grade_rejects_boundaries(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-0.01, 15), (4.01, 15), (3.5, -1)],
)
def test_scholarship_rejects_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("lab", "must_raise"),
    [
        (40, False),
        pytest.param(
            41,
            True,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Specification limits lab to 40; implementation accepts 41",
            ),
        ),
        pytest.param(
            50,
            True,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Specification limits lab to 40; implementation accepts 50",
            ),
        ),
        (-1, True),
    ],
)
def test_total_score_lab_boundary(lab, must_raise):
    if must_raise:
        with pytest.raises(ValueError):
            calc.total_score(10, lab, 10, 10, 30)
    else:
        assert calc.total_score(10, lab, 10, 10, 30) == 100


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((10, 40, 10, 10, 30), 100),
        ((0, 0, 0, 0, 0), 0),
    ],
)
def test_total_score_valid_boundaries(args, expected):
    assert calc.total_score(*args) == expected


@pytest.mark.parametrize(
    ("score", "grade"),
    [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (59.99, "F")],
)
def test_letter_grade_partitions(score, grade):
    assert calc.letter_grade(score) == grade


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 90], 4.0),
    ],
)
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.0, 4, False, 50),
        (2.0, 20, True, 0),
    ],
)
def test_scholarship_decision_table(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected

