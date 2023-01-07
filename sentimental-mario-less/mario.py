# TODO
from cs50 import get_int

while (number > 8):
    number = get_int("Enter the height of pyramid: ")

for i in range(number - 1):
    j = 1
    for j in range(number - 1):
        print("#")