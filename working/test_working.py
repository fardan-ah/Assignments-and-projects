from working import convert
import pytest

def test_correctness():
    assert convert("10:30 PM to 8:50 AM") == "22:30 to 08:50"
    assert convert("10 PM to 8 AM") == "22:00 to 08:00"
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"

def test_exception():
    with pytest.raises(ValueError):
        convert("13:30 PM to 12:54 AM")
    with pytest.raises(ValueError):
        convert("11:20PM to 12:52AM")

def test_error():
    with pytest.raises(ValueError):
        convert(" to ")

def incorrect():
    assert convert("12 AM to 12 PM") != "1"