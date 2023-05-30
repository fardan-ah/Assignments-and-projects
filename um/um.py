import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    list = re.findall(r"\bu[m]{1}[^a-z]{1}\s?", s, re.IGNORECASE)
    return len(list)


if __name__ == "__main__":
    main()

