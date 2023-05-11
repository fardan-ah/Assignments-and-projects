# ValueError: Inapproriate value for a variable.
# ZeroDivisionError: Second arg is "0"


def main():
    ...


def convert(fraction):
    ...


def gauge(percentage):
    ...


if __name__ == "__main__":
    main()
while True:
    try:
        x, y= input("Fraction: ").split("/")
        if int(x) > int(y):
            tmp += 1
        percentage = round((int(x)/int(y)) * 100)
    except(ValueError, ZeroDivisionError, NameError):
        pass
    else:
        break
if percentage <= 1:
    print("E")
elif percentage == 99 or percentage == 100:
    print("F")
else:
    print(f"{percentage}%")
