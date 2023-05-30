from um import count

def test_UM():
    assert count("um") == 1
    assert("umm") == 0

def test_spaces():
    assert count(" um ") == 1
    assert count("hello um my name is umm fardan") == 1

def test_cases():
    assert count("Um") == 1
    assert count("Um i used to go there but now um umm i don't like to..") == 2