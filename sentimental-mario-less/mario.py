# TODO
from cs50 import get_int

number = get_int("Enter the height of pyramid: ")
if number > 8:

else:
    for i in range(number - 1):
        j = 1
        for j in range(number - 1):
            print("#")