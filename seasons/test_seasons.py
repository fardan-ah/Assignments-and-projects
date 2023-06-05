from seasons import convert_to_minutes
import pytest

def test_IsValid():
    assert convert_to_minutes("2022-06-05") == "Five hundred twenty-five thousand, six hundred minutes"
    assert convert_to_minutes("2021-06-05") == "One million, fifty-one thousand, two hundred minutes"


def test_IsNotValid():
    with pytest.raises(ValueError):
        convert_to_minutes("20222-12-12")