#<iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
#https://www.youtube.com/embed/xvFZjo5PgG0
#https://youtu.be/xvFZjo5PgG0
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    matches = re.search(r"https?://(?:www\.)?youtube\.com/embed/(.+)(?:[a-z></']+)", s)
    url = re.sub(r'"></iframe>', '', matches.group(1))
    print(f"https://youtu.be/{url}")


if __name__ == "__main__":
    main()