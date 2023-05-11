from plates import is_valid, is_valid_alpha, is_valid_nums


def test_alphanumerics():
    is valid("CS50!") == False


def test_first_letter():
    is_valid("1S50") == False
    is_valid("3nglish") == False


def test_length():
    is_valid("helloworld") == False


def test_digits():
    is_valid("hell0w0rld") == False


def test_zero():
    is_valid("CS05") == False