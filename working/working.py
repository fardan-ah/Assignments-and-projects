import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    matches = re.search(r"^\d{2}(\:\d{2})?(\s+\w+\s+)to\d+(?:\:\d+)?(\s+\w+\s+)$", s)
    print(matches.group(1))



if __name__ == "__main__":
    main()