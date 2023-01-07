# TODO
from cs50 import get_int


def main():
    number = get_height()

    for i in range(number):
        for j in range(number - i - 1):
            print(" ", end="")
        for k in range(i + 1):
            print("#", end="")
        print("")

# Take height from the user 1 to 8 inculsive


def get_height():
    while True:
        height = get_int("Enter the height of pyramid: ")
        if height > 0:
            if height in range(9):
                return height


main()
