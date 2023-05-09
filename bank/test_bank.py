from bank import value


def test_bank():
    assert value("Hello") == "$0"
    assert value("How you doing?") == "$20"
    assert value("What's happening") == "$100"


def test_cases():
    assert value("Wassup") == "$100"
    assert value("WaZZa") == "$100"


def test_phrase():
    assert value("Hi my name is cs50") == "$20"
    assert value("Welcome to our house") == "$100"