from twttr import shorten

def test_twttr():
    assert shorten("twitter") == ['t', 'w','t','t','r']
    assert shorten("google") == ['g', 'g','l']
    assert shorten("vowel") == ['v', 'w','l']
