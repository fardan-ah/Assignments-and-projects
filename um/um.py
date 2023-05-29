import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    list = re.findall(r"\b(um)*", s)
    print(list)

if __name__ == " __main__":
    main()
if __name__ == "__main__":
    main()