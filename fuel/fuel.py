# ValueError: Inapproriate value for a variable.
# ZeroDivisionError: Second arg is "0"

while True:
    try:
        x, y= int(input("Fraction: ")).split("/")
        percentage = (x/y) * 100
        if 0 < percentage
        print(f"{percentage}%")
    except(ValueError, ZeroDivisionError):
        pass
