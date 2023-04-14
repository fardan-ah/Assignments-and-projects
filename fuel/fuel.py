# ValueError: Inapproriate value for a variable.
# ZeroDivisionError: Second arg is "0"

while True:
    try:
        x, y= int(input("Fraction: ").split("/"))
        percentage = round((int(x)/int(y)) * 100)
    except(ValueError, ZeroDivisionError):
        pass
    except x > y:
        pass
    else:
        break
if percentage <= 1:
    print("E")
elif percentage == [99, 100]:
    print("F")
else:
    print(f"{percentage}%")
