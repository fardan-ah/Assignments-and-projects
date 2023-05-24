from numb3rs import validate
import pytest

def test_exceptions():
    with pytest.raises(SystemExit):
        validate("375.1.2.3")