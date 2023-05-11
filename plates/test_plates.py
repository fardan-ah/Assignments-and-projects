from plates import is_valid


def test_alphanumerics():
    assert is_valid("CS50!") == False

def test_first_letter():
    assert is_valid("1S50") == False
    assert is_valid("3nglish") == False


def test_length():
    assert is_valid("helloworld") == False


def test_digits():
    assert is_valid("hell0w0rld") == False


def test_zero():
    assert is_valid("CS05") == False