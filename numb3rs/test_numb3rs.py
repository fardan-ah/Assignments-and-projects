from numb3rs import validate


def test_exceptions():
    assert validate("375.1.2.3") == False

def test_format():
    assert validate("255.255.255.255.255") == False
    assert validate("2.275.1.3") == False

#def first_para():


