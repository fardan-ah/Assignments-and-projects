from twttr import shorten

def test_twttr():
    assert shorten("twitter") == 'twttr'


def test_novowels():
    assert shorten("bnk") == 'bnk'
    assert shorten("cs50") == 'cs50'
    assert shorten("google") =='ggl'
    assert shorten("vowel") == 'vwl'


def test_uppercase():
    assert shorten("Bnk") == ['B', 'n','k']
    assert shorten("cS50") == ['c', 'S','5','0']


def test_lowercase():
    assert shorten("KNIght") == ['K', 'N','I', 'g', 'h', 't']
    assert shorten("fooTBALL") == ['f', 'o','o','T', 'B'. 'A', 'L', 'L']