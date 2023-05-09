from twttr import shorten

def test_twttr():
    assert shorten("twitter") == 'twttr'
    assert shorten("google") =='ggl'
    assert shorten("vowel") == 'vwl'


def test_novowels():
    assert shorten("bnk") == 'bnk'
    assert shorten("cs50") == 'cs50'


def test_uppercase():
    assert shorten("bnk") == ['b', 'n','k']
    assert shorten("cs50") == ['c', 's','5','0']