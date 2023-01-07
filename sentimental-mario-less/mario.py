# TODO
from cs50 import get_int

def main():
    number = get_height()
    for i in range(number - 1):
        for j in range(number - 1):
            for k in range(number - 1):

        print("#", end="")


def get_height():
    while True:
        height = get_int("Enter the height of pyramid: ")
        if height <= 8:
            return height

main()
