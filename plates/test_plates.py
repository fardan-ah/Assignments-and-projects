from plates import is_valid, is_valid_alpha, is_valid_nums


#def test_alphanumerics():
  #  is_valid("CS50!") == False


def test_first_letter():
    is_valid_alpha("1S50") == False
    is_valid_alpha("3nglish") == False


def test_length():
    is_valid("helloworld") == False


def test_digits():
    is_valid_nums("hell0w0rld") == False


def test_zero():
    is_valid_nums("CS05") == False