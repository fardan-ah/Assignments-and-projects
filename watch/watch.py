
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if not(matches := re.search(r"https?://(?:www\.)?youtube\.com/embed/(.{11})", s)):
        return None
    else:
        return f"https://youtu.be/{matches.group(1)}"


if __name__ == "__main__":
    main()