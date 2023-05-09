from bank import value


def test_bank():
    #assert value("hello") == "$0"
    assert value("how you doing?") == "$20"
    assert value("what's happening") == "$100"


def test_cases():
    assert value("Wassup") == "$100"
    assert value("WaZZa") == "$100"


def test_phrase():
    assert value("Hi my name is cs50") == "$20"
    assert value("Welcome to our house") == "$100"