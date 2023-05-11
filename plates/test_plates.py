from plates import is_valid


def test_firstcharact():
    assert is_valid("12345") == False


def test_alphanumerics():
    assert is_valid("CS50!") == False

def test_isvalid():
    assert is_valid("ECTO88") == True
    assert is_valid("H") == False
    assert is_valid("PI3.14") == False


def test_length():
    assert is_valid("helloworld") == False


def test_digits():
    assert is_valid("CS50p") == False


def test_zero():
    assert is_valid("CS05") == False