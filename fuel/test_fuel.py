from fuel import convert, gauge
import pytest


def test_exceptions():
    with pytest.raises(ValueError):
         assert convert("cat/dog")
    with pytest.raises(ZeroDivisionError):
         assert convert("1/0")




def test_empty():
    assert gauge(1) == "E"


def test_print_mistakes():
    assert gauge(67) == "67%"


def test_full():
    assert gauge(99) == "F"