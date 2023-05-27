import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    if not(matches := re.search(r"^\d+(\:\d+)?(\s+\w+\s+)to\d+(?:\:\d+)?(\s+\w+\s+)$", s)):
        print(matches.group(1))
        return None


if __name__ == "__main__":
    main()