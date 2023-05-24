from numb3rs import validate


def test_exceptions():
    assert validate("375.1.2.3") == False

def test_format():
    assert validate("255.255.255.255.255") == False

def first_para():
    assert validate("2.275.312.467") == False

