#<iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
#https://www.youtube.com/embed/xvFZjo5PgG0
#https://youtu.be/xvFZjo5PgG0
import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    matches = re.search(r"https?://(?:www\.)?youtube\.com/embed/(?:.+)", s)
    url = re.sub(r"<iframe src=", "", s)
    print(f"It is: {url}")


if __name__ == "__main__":
    main()