#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_22 = True
    var_23 = calc_.scholarship(gpa_val=var_22, credits=True, has_violation=[])
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=set())


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"5\xa9\xc4\xc6\x9fm\xd9!\xcd")


def test_2():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-6.01, credits={"dXiSRS4", 3.0, True}, has_violation=3.4
        )


def test_3():
    var_0 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1, lab=1, quiz1=[-528, 435], quiz2={"F;qPBCg", 123}, exam=var_0
        )


def test_4():
    var_0 = calc_.letter_grade(score=60)
    assert var_0 == "D"


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1220.02)


def test_6():
    var_22 = True
    var_44 = calc_.total_score(
        att=var_22, lab=var_22, quiz1=var_22, quiz2=var_22, exam=var_22
    )
    assert var_44 == 5


def test_7():
    var_0 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3459.44, lab="Сорил 0-10 хооронд", quiz1=None, quiz2=[], exam=var_0
        )


def test_8():
    var_22 = True
    var_23 = calc_.scholarship(gpa_val=var_22, credits=True, has_violation=[])
    assert var_23 == 0


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2129, credits=float, has_violation=False)


def test_10():
    var_31 = calc_.letter_grade(score=True)
    assert var_31 == "F"


def test_11():
    var_1 = b"\nO`\rh\xe6:n\x15]\x0c\xf1\xa1\xe3\xde0"
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_1)


@pytest.mark.xfail(strict=True)
def test_12():
    var_31 = calc_.gpa(scores=[True])
    assert var_31 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_32 = bytes
    calc_.gpa(scores=var_32)


def test_13():
    var_22 = False
    var_25 = calc_.scholarship(
        gpa_val=var_22, credits=var_22, has_violation=complex(3143.0, -701.0)
    )
    assert var_25 == 0


def test_14():
    var_0 = abs
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-741, quiz1=set(), quiz2=var_0, exam=var_0)


def test_15():
    var_22 = True
    var_23 = calc_.scholarship(gpa_val=var_22, credits=True, has_violation=[])
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_22, lab=var_22, quiz1=var_23, quiz2=var_22, exam=-1572.4
        )


def test_16():
    var_22 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=var_22,
            quiz1=2532,
            quiz2={var_22, "cqu+Zw~leV", 185.59},
            exam=var_22,
        )


def test_17():
    var_9 = lambda *args, **kwargs: ["|L"]
    var_10 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=167.97, quiz1=var_9, quiz2=var_9, exam=var_10)


def test_18():
    var_22 = True
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_22, credits=-721, has_violation=var_22)


def test_19():
    var_22 = False
    var_48 = calc_.scholarship(gpa_val=var_22, credits=var_22, has_violation=var_22)
    assert var_48 == 0
    var_49 = calc_.total_score(
        att=False, lab=var_22, quiz1=var_22, quiz2=var_22, exam=var_22
    )
    assert var_49 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_22, lab=var_49, quiz1=var_49, quiz2=1583, exam=var_49)


def test_20():
    var_1 = b"LR\xae\xb7)"
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_1)


def test_21():
    var_22 = False
    var_52 = calc_.scholarship(gpa_val=var_22, credits=var_22, has_violation=set())
    assert var_52 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_22, lab=var_22, quiz1=-1433, quiz2=var_52, exam=None)


def test_22():
    var_22 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_22, lab=var_22, quiz1=var_22, quiz2=var_22, exam=2557.19
        )


def test_23():
    var_22 = True
    var_68 = calc_.scholarship(gpa_val=var_22, credits=var_22, has_violation=var_22)
    assert var_68 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_68, lab=var_22, quiz1=var_68, quiz2=-665, exam=True)


def test_24():
    var_22 = 3
    var_92 = calc_.scholarship(gpa_val=var_22, credits=var_22, has_violation=set())
    assert var_92 == 50


def test_25():
    var_22 = 4
    var_92 = calc_.scholarship(gpa_val=var_22, credits=var_22, has_violation=set())
    assert var_92 == 50


def test_26():
    var_22 = 4
    var_101 = calc_.scholarship(gpa_val=var_22, credits=var_22, has_violation=set())
    assert var_101 == 50
    var_102 = calc_.scholarship(gpa_val=var_22, credits=var_101, has_violation=None)
    assert var_102 == 100
