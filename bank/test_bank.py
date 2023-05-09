from bank import value

def test_bank():
    assert value("hello") == "$0"
    assert value("how you doing?") == "$20"
    assert value("What's happening") == "$100"

