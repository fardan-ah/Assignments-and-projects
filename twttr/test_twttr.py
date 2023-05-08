from twttr import shorten
import sys


def main():
    test_twttr()
    sys.exit(0)


def test_twttr():
    assert shorten("twitter") == ['t', 'w','t','t','r']
    assert shorten("google") == ['g', 'g','l']
    assert shorten("vowel") == ['v', 'w','l']

main()