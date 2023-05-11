# ValueError: Inapproriate value for a variable.
# ZeroDivisionError: Second arg is "0"


def main():
    user_input = input("Fraction: ")
    fuel = convert(user_input)
    result = gauge(fuel)
    print(result)


# Converts the given string into a fraction
def convert(fraction):
    while True:
        try:
            x, y = fraction.split("/")
            if int(x) > int(y):
                tmp += 1
            return round((int(x)/int(y)) * 100)
        except(ValueError, ZeroDivisionError, NameError):
            pass
        else:
            break


# Gives the result for the provided percentage
def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage == 99 or percentage == 100:
        return "F"
    else:
        return f"{percentage}"


if __name__ == "__main__":
    main()

