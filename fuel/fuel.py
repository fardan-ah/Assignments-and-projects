# ValueError: Inapproriate value for a variable.
# ZeroDivisionError: Second arg is "0"

while True:
    try:
        x, y= input("Fraction: ").split("/")
        percentage = int((int(x)/int(y)) * 100)
        if percentage <= 1:
            print("E")
        elif percentage >= 99:
            print("F")
        else:
            print(f"{percentage}%")
    except(ValueError, ZeroDivisionError):
        pass
