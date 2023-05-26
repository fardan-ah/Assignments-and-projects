#<iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
#https://www.youtube.com/embed/xvFZjo5PgG0
#https://youtu.be/xvFZjo5PgG0
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    matches = re.search(r"src='https?://(?:www\.)?youtube\.com/embed/(.+?)", s)
    return f"https://youtu.be/{matches.group(1)}"


if __name__ == "__main__":
    main()