import re
import sys
from datetime import date, timedelta
import inflect


def main():

    # User's date of birth
    user = input("Date of Birth: ")

    # Date should follow the format "YYYY-MM-DD"
    if not (valid_date := re.search(r"^(\d{4})\-(\d{2})\-(\d{2})$", user)):
        sys.exit("Invalid date")
    else:
        u_year, u_month, u_date = valid_date.group(1), valid_date.group(2), valid_date.group(3)

        # Convert User's birth date in 'datetime.date' type
        user_birth = date(int(u_year), int(u_month), int(u_date))

    # Age of the person
    age = date.__sub__(date.today(), user_birth)
    minutes = int(age.days) * 1440
    """
    i = timedelta(days=age)
    print(i.minutes)
    """
    words = inflect.engine()
    english = words.number_to_words(minutes)
    print(english)


    # Convert that age into English words
    # Print out the age (in minutes)



if __name__ == "__main__":
    main()