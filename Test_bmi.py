import Lab2_2520_new.bmi as bmi

def test_bmi_normal_weight():
    answer = 0
    result = bmi.calculate_bmi(1.73, 57)
    assert (result == answer)


def test_bmi_under_weight():
    answer = -1
    result = bmi.calculate_bmi(1.73, 37)
    assert (result == answer)


def test_bmi_over_weight():
    answer = 1
    result = bmi.calculate_bmi(1.73, 87)
    assert (result == answer)

