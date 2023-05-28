import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    # In matches.group list, 1: fir_hour, 2: fir_min, 3: AM/PM, 4: sec_hour, 5: sec_min, 6: AM/PM
    if not(matches := re.search(r"([0]?\d){1}(?:\:([0-5][0-9]){1})?\s{1}(\w{2})\s{1}to\s{1}([0]?\d){1}(?:\:([0-5][0-9]){1})?\s{1}(\w{2})", s)):
        raise ValueError
    else:
        # For afternoon:
        if "PM" in matches.group(3):
            fir_hours = int(matches.group(1) + 12)
        if "PM" in matches.group(6):
            sec_hours = int(matches.group(4) + 12)
        if ["AM","12"] in (matches.group(1) or matches.group(4)) :


        return matches.group(1),  matches.group(2),matches.group(3),  matches.group(4),  matches.group(5), matches.group(6)



if __name__ == "__main__":
    main()