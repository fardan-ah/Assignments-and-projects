# TODO
from cs50 import get_int

number = get_int("Enter the height of pyramid: ")
if number > 8:
    while (number > 8):
        number = get_int("Enter the height of pyramid: ")

for i in range(number - 1):
    for j in range(number - 1):
        print(" ")
    for k in range(number - k):
        print("#")
    print("")
