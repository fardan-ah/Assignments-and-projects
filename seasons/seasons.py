import re
import sys
import datetime


def main():

    if not (valid_date := (r"(\d)+\-(\d)+\-(\d)+", input("Date of Birth: "))):
        sys.exit(1)
    else:
        #year, month, date = valid_date.group(1), valid_date.group(2), valid_date.group(3)
        print(valid_date.group(1))



if __name__ == "__main__":
    main()