import re
import sys
import datetime


def main():

    # User's date of birth
    user = input("Date of Birth: ")

    # Date should follow this fromat: YYYY-MM-DD
    if not (valid_date := re.search(r"^(\d{4})\-(\d{2})\-(\d{2})$", user)):
        sys.exit("Invalid date")
    else:
        # User's date of birth
        u_year, u_month, u_date = valid_date.group(1), valid_date.group(2), valid_date.group(3)

    # Age of the person
    today = datetime.date.today()
    #age = date.today.year() - u_year
    print(datetime.date.__sub__(today - datetime.date(user)))
    #print(time.time())

    # Convert that age into English words
    # Print out the age (in minutes)



if __name__ == "__main__":
    main()