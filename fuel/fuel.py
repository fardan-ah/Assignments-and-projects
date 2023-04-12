# ValueError: Inapproriate value for a variable.
# ZeroDivisionError: Second arg is "0"

while True:
    try:
        x, y= int(input("Fraction: ")).split("/")
        per
        print(f"{(x/y) * 100}")
    except(ValueError, ZeroDivisionError):
        pass
