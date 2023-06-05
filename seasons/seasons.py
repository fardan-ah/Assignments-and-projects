import re
import sys
from datetime import date, timedelta
import inflect


def main():
    print(convert_to_minutes(input("Date of Birth: ")))


def convert_to_minutes(user):

    # Date should follow the format "YYYY-MM-DD"
    if not (valid_date := re.search(r"^(\d{4})\-(\d{2})\-(\d{2})$", user)):
        sys.exit("Invalid date")
    else:
        u_year, u_month, u_date = valid_date.group(1), valid_date.group(2), valid_date.group(3)

        # Convert User's birth date in 'datetime.date' type
        user_birth = date(int(u_year), int(u_month), int(u_date))

    # Age of the person in days
    #__sub__ function returns the subtraction between two dates in "datetime.timedelta" type
    age = date.__sub__(date.today(), user_birth)

    # Convert the days into minutes by multiplying it with minutes present per day (1 x 24 x 60 = 1,440 min)
    minutes = int(age.days) * 1440

    # Convert minutes (integers) into English words using lib inflect
    words = inflect.engine()
    english = words.number_to_words(minutes)

    # return with first letter capitalized, 'and' word removed and minutes suffix added
    return f"{english.capitalize().replace(' and', '')} minutes"




if __name__ == "__main__":
    main()