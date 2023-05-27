import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    matches = re.search(r"\d+(?:\:\d+)? \w+ to \d+(?:\:\d+)?")


if __name__ == "__main__":
    main()