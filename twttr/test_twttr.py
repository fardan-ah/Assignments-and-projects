from twttr import shorten

def test_twttr():
    assert shorten("twitter") == 'twttr'


def test_novowels():
    assert shorten("bnk") == 'bnk'
    assert shorten("cs50") == 'cs50'
    assert shorten("google") =='ggl'
    assert shorten("vowel") == 'vwl'


def test_uppercase():
    assert shorten("Bnk") == "Bnk"
    assert shorten("cS50") == "cS50"


def test_lowercase():
    assert shorten("KNIght") == "KNght"
    assert shorten("fooTBALL") == "fTBLL"


def test_punctuation():
    assert shorten("hello world!") == "hll wrld!"