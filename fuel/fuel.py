# ValueError: Inapproriate value for a variable.
# ZeroDivisionError: Second arg is "0"

while True:
    try:
        x, y= int(input("Fraction: ")).split("/")
    except(ValueError, ZeroDivisionError):
        pass
