def main():
    tme = convert(input("What time is it? "))
    if 7 <= tme <= 8:
        print("breakfast time")
    if 12 <= tme <= 13:
        print("Lunch time")
    if 18 <= tme <= 19:
        print("Dinner time")


def convert(time):
    hours, minutes = time.split(":")
    minutes = float(minutes) / 60
    return float(hours) + minutes


if __name__ == "__main__":
    main()