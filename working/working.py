import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    matches = re.search(r"^\d{1,2}(\:\d{1,2})?\s{1}[A|P|M]{1}to\s{1}\d{1,2}(\:\d{1,2})?\s{1}[A|P|M]{1}$", s)
    print(matches.group(1))



if __name__ == "__main__":
    main()