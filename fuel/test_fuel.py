from fuel import convert, gauge
import pytest


def test_exceptions():
    assert convert("cat/dog") with pytest.raises(ValueError):
        1/0
    assert convert("1/0") with pytest.raises(ZeroDivisionError):
        1/0




def test_empty():
    assert gauge(1) == "E"


def test_print_mistakes():
    assert gauge(67) == "67%"


def test_full():
    assert gauge(99) == "F"