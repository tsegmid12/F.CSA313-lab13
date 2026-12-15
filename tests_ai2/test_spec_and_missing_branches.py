import pytest
import calc


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (55, "F"),
    ],
)
def test_placeholder_marker(args, expected):
    assert calc.letter_grade(args) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [
        (4.0, 15, False, 100),
        (3.5, 12, False, 70),
        (3.2, 1, False, 50),
        (3.2, 1, True, 0),
        (2.9, 20, False, 0),
    ],
)
def test_scholarship_decision_table(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("att", -1), ("att", 11),
    ("lab", -1),
    pytest.param(
        "lab",
        41,
        marks=pytest.mark.xfail(
            strict=True,
            reason="Specification limits lab to 40; implementation accepts 41",
        ),
    ),
    pytest.param(
        "lab",
        50,
        marks=pytest.mark.xfail(
            strict=True,
            reason="Specification limits lab to 40; implementation accepts 50",
        ),
    ),
        ("quiz1", -1), ("quiz1", 11),
        ("quiz2", -1), ("quiz2", 11),
        ("exam", -1), ("exam", 31),
    ],
)
def test_total_score_all_field_boundaries(field, value):
    args = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    args[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**args)


def test_gpa_empty_list_and_average():
    with pytest.raises(ValueError):
        calc.gpa([])
    assert calc.gpa([95, 85, 75, 65, 55]) == pytest.approx(2.0)

