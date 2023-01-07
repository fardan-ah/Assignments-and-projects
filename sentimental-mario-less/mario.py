# TODO
from cs50 import get_int

def main():
    number = get_height()

    for i in range(number):
        i += 1
        for j in range(i <= number):
            print(" ", end="")
        i -= 1
        for k in range(i + 1):
            print("#", end="")
        print("")


def get_height():
    while True:
        height = get_int("Enter the height of pyramid: ")
        if height <= 8:
            return height
        elif height >= 1:
            return height

main()
