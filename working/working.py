import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    if not(matches := re.search(r"^\d+(?:\:\d+)? \w+ to \d+(?:\:\d+)? \w+$", s)):
        return None


if __name__ == "__main__":
    main()