import re
import sys
from datetime import date


def main():
    """
    # Date should follow this fromat: YYYY-MM-DD
    if not (valid_date := re.search(r"^(\d{4})\-(\d{2})\-(\d{2})$", input("Date of Birth: "))):
        sys.exit("Invalid date")
    else:
        year, month, date = valid_date.group(1), valid_date.group(2), valid_date.group(3)
        print(year, month, date)
    """
    # Age of the person
    #today =
    #year = re.sub(r"^(/d{4})\-/d{2}\-\d{2}$", "", date.today())

    print(type(date.today()))

    # Convert that age into English words
    # Print out the age (in minutes)



if __name__ == "__main__":
    main()