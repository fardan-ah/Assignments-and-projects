import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    # In matches.group list, 1: fir_hour, 2: fir_min, 3: AM/PM, 4: sec_hour, 5: sec_min, 6: AM/PM
    if not(matches := re.search(r"([0]?\d){1}(?:\:([0-5][0-9]){1})?\s{1}(\w{2})\s{1}to\s{1}([0]?\d){1}(?:\:([0-5][0-9]){1})?\s{1}(\w{2})", s)):
        raise ValueError
    else:
        if "PM" in matches.groups(1):
            if "PM" in matches.group(3):
                fir_hour = int(matches.group(1)) + 12
            if "PM" in matches.group(6):
                sec_hour = int(matches.group(4)) + 12
            else:
                fir_hour = matches.group(1)
                sec_hour = matches.group(4)
        if "AM" in matches.groups(1):
            if "AM" in matches.group(3) and "12" in matches.group(1):
                fir_hour = "00"
            if "AM" in matches.group(6) and "12" in matches.group(4):
                sec_hour = "00"
            else:

        return f"{fir_hour}:{matches.group(2)} {sec_hour}:{matches.group(5)}"



if __name__ == "__main__":
    main()