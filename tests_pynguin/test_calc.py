#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xc7\r\x9aI\xcd\xce\x974\xeb")


def test_1():
    var_0 = False
    var_126 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_126 == 0


def test_2():
    var_0 = True
    var_1 = calc_.total_score(att=True, lab=True, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_1 == 5


def test_3():
    var_5 = calc_.letter_grade(score=30)
    assert var_5 == "F"


def test_4():
    var_0 = True
    var_1 = calc_.total_score(att=True, lab=True, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_1 == 5
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1302.0)


def test_5():
    var_5 = calc_.letter_grade(score=50)
    assert var_5 == "F"
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_6():
    var_5 = calc_.letter_grade(score=50)
    assert var_5 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(att=-394, lab=var_5, quiz1=var_5, quiz2=(), exam=var_5)


@pytest.mark.xfail(strict=True)
def test_7():
    var_67 = calc_.letter_grade(score=90)
    assert var_67 == "A"
    var_50 = lambda *args, **kwargs: []
    calc_.gpa(scores=var_50)


def test_8():
    var_0 = True
    var_276 = calc_.scholarship(gpa_val=3.4, credits=var_0, has_violation=None)
    assert var_276 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_276,
            credits=complex(-168.3, -3924.350443),
            has_violation={"B": 760.93},
        )


def test_9():
    var_54 = calc_.letter_grade(score=True)
    assert var_54 == "F"
    var_57 = int
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-12, credits=var_57, has_violation=-3975)


def test_10():
    var_0 = True
    var_271 = calc_.scholarship(gpa_val=3.4, credits=var_0, has_violation=None)
    assert var_271 == 50
    var_272 = lambda *args, **kwargs: "Буруу оролт"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_271, lab=var_272, quiz1=var_272, quiz2=var_0, exam=var_272
        )


def test_11():
    var_69 = calc_.gpa(scores={70, 3.0})
    assert var_69 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x07\x11Quu\x86|\xb5\x92\xcf\xc8\x9b\x8a\x9b66")


def test_13():
    var_0 = list
    var_1 = calc_.scholarship(gpa_val=False, credits=2569.83, has_violation=var_0)
    assert var_1 == 0


def test_14():
    var_0 = 155.67400235881396
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=True, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_15():
    var_0 = list
    var_1 = calc_.scholarship(gpa_val=False, credits=2569.83, has_violation=var_0)
    assert var_1 == 0
    var_67 = calc_.scholarship(gpa_val=var_1, credits=var_1, has_violation=var_1)
    assert var_67 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_67,
            lab=1564.2,
            quiz1=b"\xc6\x9f\xef\x94\xa0\xefF\xd6\xfeG\xc1)/\xa3\xad",
            quiz2=None,
            exam=var_0,
        )


def test_16():
    var_0 = -209.5
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=True, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_17():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=-1605.9,
            quiz1={"Лаб 0-40 хооронд": var_0, "A": False, "C": var_0},
            quiz2=None,
            exam=bytes,
        )


def test_18():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-1026, has_violation=3.4)


def test_19():
    var_0 = False
    var_139 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=())
    assert var_139 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b":<mj\xf3\xc9)\x98\xc1\xd2.\xcf\x97u\x97h\xe8")


def test_20():
    var_0 = False
    var_146 = 71.48
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=var_0, quiz2=var_146, exam=var_146
        )


def test_21():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=135)


def test_22():
    var_0 = False
    var_160 = calc_.letter_grade(score=var_0)
    assert var_160 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=var_0, quiz2=-1169.92, exam=var_160
        )


def test_23():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-1)


def test_24():
    var_0 = False
    var_185 = calc_.scholarship(gpa_val=3.0, credits=var_0, has_violation=var_0)
    assert var_185 == 50


def test_25():
    var_0 = True
    var_263 = calc_.scholarship(gpa_val=3.4, credits=var_0, has_violation=None)
    assert var_263 == 50


def test_26():
    var_0 = 2807.8
    var_310 = calc_.scholarship(gpa_val=3.4, credits=var_0, has_violation=None)
    assert var_310 == 70
