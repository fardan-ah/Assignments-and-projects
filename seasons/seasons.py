import re
import sys
import datetime


def main():

    # Date should follow this pattern: YYYY-MM-DD
    if not (valid_date := re.search(r"^(\d{4})\-(\d{2})\-(\d{2})$", input("Date of Birth: "))):
        sys.exit("Invalid date")
    else:
        year, month, date = valid_date.group(1), valid_date.group(2), valid_date.group(3)
        print(year, month, date)

    current_date = 



if __name__ == "__main__":
    main()