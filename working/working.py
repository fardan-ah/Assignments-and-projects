import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    # In matches.group list, 1: fir_hour, 2: fir_min, 3: AM/PM, 4: sec_hour, 5: sec_min, 6: AM/PM
    if not(matches := re.search(r"([0]?\d){1,2}(?:\:([0-5][0-9]){1})?\s{1}(\w{2})\s{1}to\s{1}([0]?\d){1,2}(?:\:([0-5][0-9]){1})?\s{1}(\w{2})", s)):
        raise ValueError
    else:

        # Formatting former time provided by the user with condition AM/PM
        if "AM" in matches.group(3):
            if "12" not in matches.group(1):
                fir_hour = matches.group(1)
            else:
                fir_hour = "00"
        if "PM" in matches.group(3):
            if "12" not in matches.group(1):
                fir_hour = matches.group(1)
            else:
                fir_hour = int(matches.group(1)) + 12

        # Formatting latter time provided by the user with condition AM/PM
        if "AM" in matches.group(6):
            if "12" not in matches.group(4) :
                sec_hour = matches.group(4)
            else:
                sec_hour = "00"
        if "PM" in matches.group(6):
            if "12" not in matches.group(4):
                sec_hour = matches.group(4)
            else:
                sec_hour = int(matches.group(4)) + 12

        # Prefix with '0'
        if int(fir_hour) < 10 and int(sec_hour) < 10:
            if matches.group(2) == None and matches.group(5) == None:
                return f"{int(fir_hour):02}:00 to {int(sec_hour):02}:00"
            elif matches.group(2) != None and matches.group(5) == None:
                return f"{int(fir_hour):02}{matches.group(2)} to {int(sec_hour):02}:00"
            elif matches.group(2) == None and matches.group(5) != None:
                return f"{int(fir_hour):02}:00 to {int(sec_hour):02}:{matches.group(5)}"
            else:
                return f"{int(fir_hour):02}:{matches.group(2)} to {int(sec_hour):02}:{matches.group(5)}"
        if int(fir_hour) < 10:
            if matches.group(2) == None and matches.group(5) == None:
                return f"{int(fir_hour):02}:00 to {sec_hour}:00"
            elif matches.group(2) != None and matches.group(5) == None:
                return f"{int(fir_hour):02}{matches.group(2)} to {sec_hour}:00"
            elif matches.group(2) == None and matches.group(5) != None:
                return f"{int(fir_hour):02}:00 to {sec_hour}:{matches.group(5)}"
            else:
                return f"{int(fir_hour):02}:{matches.group(2)} to {int(sec_hour):02}:{matches.group(5)}"
        if int(sec_hour) < 10:
            if matches.group(2) == None and matches.group(5) == None:
                return f"{fir_hour}:00 to {int(sec_hour):02}:00"
            elif matches.group(2) != None and matches.group(5) == None:
                return f"{fir_hour}{matches.group(2)} to {int(sec_hour):02}:00"
            elif matches.group(2) == None and matches.group(5) != None:
                return f"{fir_hour}:00 to {int(sec_hour):02}:{matches.group(5)}"
            else:
                return f"{int(fir_hour):02}:{matches.group(2)} to {int(sec_hour):02}:{matches.group(5)}"

        else:
            if matches.group(2) == None and matches.group(5) == None:
                return f"{int(fir_hour):02}:00 to {sec_hour}:00"
            elif matches.group(2) != None and matches.group(5) == None:
                return f"{int(fir_hour):02}{matches.group(2)} to {sec_hour}:00"
            elif matches.group(2) == None and matches.group(5) != None:
                return f"{int(fir_hour):02}:00 to {sec_hour}:{matches.group(5)}"
            else:
                return f"{int(fir_hour):02}:{matches.group(2)} to {int(sec_hour):02}:{matches.group(5)}"




if __name__ == "__main__":
    main()