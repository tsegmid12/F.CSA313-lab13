"""
Independent pytest suite for calc.py (Lab 13).
Oracle = the module docstring specification, NOT the implementation.
Known spec/implementation mismatches are marked xfail(strict=True):
if the defect is fixed, the test XPASSes and strict mode turns that into a failure,
reminding the maintainer to remove the marker.
"""
import itertools
import pytest

import calc
from calc import letter_grade, gpa, scholarship, total_score

# ---------------------------------------------------------------- helpers
GRADE_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def spec_letter(score):
    """Independent oracle written from the specification."""
    if 90 <= score <= 100:
        return "A"
    if 80 <= score < 90:
        return "B"
    if 70 <= score < 80:
        return "C"
    if 60 <= score < 70:
        return "D"
    return "F"


def spec_scholarship(g, c, v):
    """Independent oracle for scholarship (inputs assumed valid)."""
    if v:
        return 0
    if g >= 3.8 and c >= 15:
        return 100
    if g >= 3.4 and c >= 12:
        return 70
    if g >= 3.0:
        return 50
    return 0


# ============================================================ letter_grade
class TestLetterGradeFunctional:
    @pytest.mark.parametrize("score,expected", [
        (95, "A"), (85, "B"), (75, "C"), (65, "D"), (30, "F"),
    ])
    def test_typical_value_in_each_band(self, score, expected):
        assert letter_grade(score) == expected

    def test_returns_str(self):
        assert isinstance(letter_grade(50), str)

    def test_accepts_float_scores(self):
        assert letter_grade(89.5) == "B"


class TestLetterGradeBoundaries:
    @pytest.mark.parametrize("score,expected", [
        (100, "A"), (90, "A"), (89.99, "B"),
        (80, "B"), (79.99, "C"),
        (70, "C"), (69.99, "D"),
        (60, "D"), (59.99, "F"),
        (0, "F"), (0.01, "F"),
    ])
    def test_band_edges(self, score, expected):
        assert letter_grade(score) == expected


class TestLetterGradeInvalid:
    @pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
    def test_out_of_range_raises_value_error(self, score):
        with pytest.raises(ValueError):
            letter_grade(score)

    def test_error_message_mentions_offending_value(self):
        with pytest.raises(ValueError, match="101"):
            letter_grade(101)


# ==================================================================== gpa
class TestGpaFunctional:
    def test_all_a(self):
        assert gpa([90, 95, 100]) == 4.0

    def test_all_f(self):
        assert gpa([0, 10, 59.99]) == 0.0

    def test_single_score(self):
        assert gpa([85]) == 3.0

    def test_mixed_scores_average(self):
        # A,B,C,D,F -> (4+3+2+1+0)/5 = 2.0
        assert gpa([95, 85, 75, 65, 30]) == pytest.approx(2.0)

    def test_non_integer_average(self):
        # A,B -> 3.5
        assert gpa([90, 80]) == pytest.approx(3.5)

    def test_uses_letter_boundaries(self):
        # 89.99 -> B(3), 90 -> A(4)
        assert gpa([89.99, 90]) == pytest.approx(3.5)

    def test_order_independent(self):
        s = [95, 62, 81, 40]
        assert gpa(s) == gpa(list(reversed(s)))

    def test_accepts_tuple(self):
        assert gpa((90, 80)) == pytest.approx(3.5)


class TestGpaInvalid:
    def test_empty_list_raises(self):
        with pytest.raises(ValueError):
            gpa([])

    @pytest.mark.parametrize("bad", [[-1], [101], [90, 101], [-5, 80]])
    def test_invalid_score_propagates_value_error(self, bad):
        with pytest.raises(ValueError):
            gpa(bad)


class TestGpaInvariants:
    @pytest.mark.parametrize("scores", [
        [0], [100], [59.99, 60, 69.99, 70], [0, 100], [90, 80, 70, 60, 0],
    ])
    def test_result_within_0_and_4(self, scores):
        assert 0 <= gpa(scores) <= 4

    def test_between_min_and_max_point(self):
        scores = [95, 72, 55, 88]
        pts = [GRADE_POINTS[spec_letter(s)] for s in scores]
        assert min(pts) <= gpa(scores) <= max(pts)

    def test_duplicating_list_keeps_gpa(self):
        s = [91, 77, 64]
        assert gpa(s * 3) == pytest.approx(gpa(s))

    def test_matches_oracle_on_grid(self):
        grid = [0, 59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90, 100]
        for a, b in itertools.product(grid, repeat=2):
            expected = (GRADE_POINTS[spec_letter(a)] + GRADE_POINTS[spec_letter(b)]) / 2
            assert gpa([a, b]) == pytest.approx(expected), (a, b)


# ============================================================ scholarship
class TestScholarshipFunctional:
    def test_top_tier(self):
        assert scholarship(4.0, 18, False) == 100

    def test_middle_tier(self):
        assert scholarship(3.5, 13, False) == 70

    def test_basic_tier(self):
        assert scholarship(3.1, 3, False) == 50

    def test_no_scholarship_low_gpa(self):
        assert scholarship(2.5, 20, False) == 0

    def test_violation_overrides_everything(self):
        assert scholarship(4.0, 30, True) == 0


class TestScholarshipBoundaries:
    # gpa 3.8 / credits 15 edge
    @pytest.mark.parametrize("g,c,expected", [
        (3.8, 15, 100),
        (3.8, 14, 70),     # credits just below 15 -> next tier
        (3.79, 15, 70),    # gpa just below 3.8 -> next tier
        (3.8, 12, 70),
        (3.8, 11, 50),     # credits below 12 -> only gpa>=3.0 rule
    ])
    def test_top_tier_edges(self, g, c, expected):
        assert scholarship(g, c, False) == expected

    # gpa 3.4 / credits 12 edge
    @pytest.mark.parametrize("g,c,expected", [
        (3.4, 12, 70),
        (3.4, 11, 50),
        (3.39, 12, 50),
        (3.39, 100, 50),
    ])
    def test_middle_tier_edges(self, g, c, expected):
        assert scholarship(g, c, False) == expected

    # gpa 3.0 edge
    @pytest.mark.parametrize("g,expected", [(3.0, 50), (2.99, 0), (0, 0)])
    def test_basic_tier_edges(self, g, expected):
        assert scholarship(g, 0, False) == expected

    @pytest.mark.parametrize("g,c", [(0, 0), (4, 0), (0, 0.0), (4, 10**6)])
    def test_extreme_valid_inputs_do_not_raise(self, g, c):
        assert scholarship(g, c, False) in (0, 50, 70, 100)


class TestScholarshipDecisionTable:
    """
    Rules (violation, gpa>=3.8, cr>=15, gpa>=3.4, cr>=12, gpa>=3.0) -> amount
    Each row is one representative combination of condition outcomes.
    """
    TABLE = [
        # id,  gpa,  credits, violation, expected
        ("R1 violation, all conds true",      4.0, 20, True,  0),
        ("R2 violation, nothing else true",   1.0,  0, True,  0),
        ("R3 gpa>=3.8 & cr>=15",              3.8, 15, False, 100),
        ("R4 gpa>=3.8 & cr in [12,15)",       3.9, 12, False, 70),
        ("R5 gpa>=3.8 & cr<12",               3.9, 11, False, 50),
        ("R6 gpa in [3.4,3.8) & cr>=15",      3.5, 16, False, 70),
        ("R7 gpa in [3.4,3.8) & cr in [12,15)", 3.5, 12, False, 70),
        ("R8 gpa in [3.4,3.8) & cr<12",       3.5, 11, False, 50),
        ("R9 gpa in [3.0,3.4) & cr>=15",      3.2, 18, False, 50),
        ("R10 gpa in [3.0,3.4) & cr<12",      3.2,  1, False, 50),
        ("R11 gpa<3.0 & cr>=15",              2.9, 18, False, 0),
        ("R12 gpa<3.0 & cr<12",               2.9,  1, False, 0),
    ]

    @pytest.mark.parametrize(
        "gpa_val,credits,viol,expected",
        [row[1:] for row in TABLE],
        ids=[row[0] for row in TABLE],
    )
    def test_rule(self, gpa_val, credits, viol, expected):
        assert scholarship(gpa_val, credits, viol) == expected

    def test_exhaustive_grid_against_oracle(self):
        gpas = [0, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0]
        creds = [0, 11, 12, 14, 15, 30]
        for g, c, v in itertools.product(gpas, creds, [False, True]):
            assert scholarship(g, c, v) == spec_scholarship(g, c, v), (g, c, v)


class TestScholarshipInvalid:
    @pytest.mark.parametrize("g,c", [
        (-0.01, 10), (4.01, 10), (-1, 0), (5, 20), (3.5, -1), (3.5, -0.01),
    ])
    @pytest.mark.parametrize("viol", [False, True])
    def test_out_of_range_raises_even_with_violation(self, g, c, viol):
        with pytest.raises(ValueError):
            scholarship(g, c, viol)


class TestScholarshipInvariants:
    def test_amount_always_in_allowed_set(self):
        for g in [0, 1, 2.99, 3, 3.4, 3.8, 4]:
            for c in [0, 11, 12, 15, 40]:
                for v in (False, True):
                    assert scholarship(g, c, v) in {0, 50, 70, 100}

    def test_monotonic_in_gpa(self):
        gs = [0, 2.5, 3.0, 3.4, 3.8, 4.0]
        for c in [0, 12, 15]:
            vals = [scholarship(g, c, False) for g in gs]
            assert vals == sorted(vals), (c, vals)

    def test_monotonic_in_credits(self):
        cs = [0, 11, 12, 14, 15, 30]
        for g in [3.0, 3.4, 3.8, 4.0]:
            vals = [scholarship(g, c, False) for c in cs]
            assert vals == sorted(vals), (g, vals)

    def test_violation_never_increases_amount(self):
        for g, c in itertools.product([0, 3.0, 3.5, 4.0], [0, 12, 15]):
            assert scholarship(g, c, True) <= scholarship(g, c, False)


# ============================================================ total_score
class TestTotalScoreFunctional:
    def test_simple_sum(self):
        assert total_score(8, 35, 7, 9, 25) == 84

    def test_all_zero(self):
        assert total_score(0, 0, 0, 0, 0) == 0

    def test_maximum_valid_is_100(self):
        assert total_score(10, 40, 10, 10, 30) == 100

    def test_float_components(self):
        assert total_score(9.5, 30.5, 8.25, 7.25, 20) == pytest.approx(75.5)

    def test_each_component_contributes_once(self):
        base = total_score(1, 1, 1, 1, 1)
        assert total_score(2, 1, 1, 1, 1) == base + 1
        assert total_score(1, 2, 1, 1, 1) == base + 1
        assert total_score(1, 1, 2, 1, 1) == base + 1
        assert total_score(1, 1, 1, 2, 1) == base + 1
        assert total_score(1, 1, 1, 1, 2) == base + 1


class TestTotalScoreBoundaries:
    @pytest.mark.parametrize("args", [
        (0, 0, 0, 0, 0), (10, 0, 0, 0, 0), (0, 40, 0, 0, 0),
        (0, 0, 10, 0, 0), (0, 0, 0, 10, 0), (0, 0, 0, 0, 30),
    ])
    def test_valid_edges_accepted(self, args):
        assert total_score(*args) == sum(args)

    @pytest.mark.parametrize("args", [
        (10.01, 0, 0, 0, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 0, 10.01, 0),
        (0, 0, 0, 0, 30.01),
        (-0.01, 0, 0, 0, 0),
        (0, -0.01, 0, 0, 0),
        (0, 0, -0.01, 0, 0),
        (0, 0, 0, -0.01, 0),
        (0, 0, 0, 0, -0.01),
    ])
    def test_just_outside_edges_rejected(self, args):
        with pytest.raises(ValueError):
            total_score(*args)

    # ---- KNOWN DEFECT: lab upper bound is 50 in code, 40 in spec ----
    @pytest.mark.xfail(
        strict=True, raises=pytest.fail.Exception,
        reason="DEFECT D1: spec says lab is 0-40, but calc.py checks `lab > 50`, "
               "so lab=40.01 is wrongly accepted.")
    def test_lab_just_above_40_rejected(self):
        with pytest.raises(ValueError):
            total_score(0, 40.01, 0, 0, 0)

    @pytest.mark.xfail(
        strict=True, raises=pytest.fail.Exception,
        reason="DEFECT D1: lab=41 is outside spec range 0-40 but is accepted.")
    def test_lab_41_rejected(self):
        with pytest.raises(ValueError):
            total_score(0, 41, 0, 0, 0)

    @pytest.mark.xfail(
        strict=True, raises=pytest.fail.Exception,
        reason="DEFECT D1: lab=50 is outside spec range 0-40 but is accepted.")
    def test_lab_50_rejected(self):
        with pytest.raises(ValueError):
            total_score(0, 50, 0, 0, 0)

    def test_lab_above_implementation_limit_is_rejected(self):
        # Passes today: the (wrong) limit of 50 still rejects 50.01.
        with pytest.raises(ValueError):
            total_score(0, 50.01, 0, 0, 0)


class TestTotalScoreInvalid:
    @pytest.mark.parametrize("args", [
        (11, 0, 0, 0, 0), (-1, 0, 0, 0, 0),
        (0, -5, 0, 0, 0), (0, 0, 11, 0, 0), (0, 0, -1, 0, 0),
        (0, 0, 0, 11, 0), (0, 0, 0, -1, 0),
        (0, 0, 0, 0, 31), (0, 0, 0, 0, -1),
        (100, 100, 100, 100, 100),
    ])
    def test_invalid_component_raises(self, args):
        with pytest.raises(ValueError):
            total_score(*args)

    def test_error_message_names_the_bad_component(self):
        with pytest.raises(ValueError, match="Ирц"):
            total_score(11, 0, 0, 0, 0)
        with pytest.raises(ValueError, match="Шалгалт"):
            total_score(0, 0, 0, 0, 31)


class TestTotalScoreInvariants:
    def test_result_always_between_0_and_100_for_spec_valid_inputs(self):
        att = [0, 5, 10]
        lab = [0, 20, 40]
        q = [0, 5, 10]
        exam = [0, 15, 30]
        for a, l, q1, q2, e in itertools.product(att, lab, q, q, exam):
            r = total_score(a, l, q1, q2, e)
            assert 0 <= r <= 100, (a, l, q1, q2, e, r)
            assert r == a + l + q1 + q2 + e

    def test_quiz_symmetry(self):
        assert total_score(5, 20, 3, 8, 10) == total_score(5, 20, 8, 3, 10)

    def test_monotonic_in_each_component(self):
        assert total_score(5, 20, 5, 5, 15) < total_score(6, 20, 5, 5, 15)
        assert total_score(5, 20, 5, 5, 15) < total_score(5, 21, 5, 5, 15)

    # ---- KNOWN DEFECT consequence: spec invariant "ALWAYS 0-100" ----
    @pytest.mark.xfail(
        strict=True, raises=AssertionError,
        reason="DEFECT D1 (consequence): with lab accepted up to 50, "
               "total_score(10, 50, 10, 10, 30) returns 110, violating the "
               "spec invariant that the result is always within 0-100 "
               "(correct behaviour: raise ValueError for lab>40).")
    def test_result_never_exceeds_100_for_any_accepted_input(self):
        try:
            r = total_score(10, 50, 10, 10, 30)
        except ValueError:
            return  # spec-correct behaviour
        assert r <= 100


# ---------------------------------------------------- exception contract
class TestExceptionContract:
    """Only ValueError is allowed for out-of-domain numeric input; no other
    exception type may leak, and valid input must never raise."""

    def test_letter_grade_only_value_error(self):
        for bad in (-1, 101):
            with pytest.raises(ValueError) as ei:
                letter_grade(bad)
            assert type(ei.value) is ValueError

    def test_gpa_empty_is_value_error_not_zero_division(self):
        with pytest.raises(ValueError) as ei:
            gpa([])
        assert not isinstance(ei.value, ZeroDivisionError)

    def test_gpa_invalid_member_is_value_error_not_key_error(self):
        with pytest.raises(ValueError):
            gpa([90, 150])

    def test_scholarship_only_value_error(self):
        with pytest.raises(ValueError) as ei:
            scholarship(5, 5, False)
        assert type(ei.value) is ValueError

    def test_total_score_only_value_error(self):
        with pytest.raises(ValueError) as ei:
            total_score(-1, 0, 0, 0, 0)
        assert type(ei.value) is ValueError

    def test_valid_inputs_never_raise(self):
        letter_grade(0); letter_grade(100)
        gpa([0]); gpa([100])
        scholarship(0, 0, False); scholarship(4, 0, True)
        total_score(0, 0, 0, 0, 0); total_score(10, 40, 10, 10, 30)

    def test_failed_calls_have_no_side_effects_on_input(self):
        scores = [95, 101]
        with pytest.raises(ValueError):
            gpa(scores)
        assert scores == [95, 101]