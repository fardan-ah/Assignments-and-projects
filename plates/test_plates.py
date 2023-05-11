from plates import is_valid


def test_first_letter():
    assert is_valid("1S50") == False
    assert is_valid("3nglish") == True


def test_length():
    assert is_valid("helloworld") == True


def test_digits():
    assert is_valid("hell0w0rld") == True


def test_zero():
    assert is_valid("CS05") == True