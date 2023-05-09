from twttr import shorten

def test_twttr():
    assert shorten("twitter") == ['t', 'w','t','t','r']
    assert shorten("google") == ['g', 'g','l']
    assert shorten("vowel") == ['v', 'w','l']


def test_novowels():
    assert shorten("bnk") == ['b', 'n','k']
    assert shorten("cs50") == ['c', 's','5','0']


def test_uppercase():
    assert shorten("bnk") == ['b', 'n','k']
    assert shorten("cs50") == ['c', 's','5','0']