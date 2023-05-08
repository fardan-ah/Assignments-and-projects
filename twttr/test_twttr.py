from twttr import shorten


def main():
    test_twttr()


def test_twttr():
    assert shorten("twitter") == ['t', 'w','t','t','r']
    assert shorten("google") == ['g', 'g','l']
    assert shorten("twitter") == ['t', 'w','t','t','r']

main()