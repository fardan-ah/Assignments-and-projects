# Max 10 questions
# 3 levels and prompt again(n)
# x + y with n digits
# three tries (eee)
import random


def main():
    level = get_level()


def get_level():
    while True:
        try:
            l = int(input("Level: "))
            if l in [1, 2, 3]:
                break
            else:
                pass
        except ValueError:
            pass

def generate_integer(level):
    ...


if __name__ == "__main__":
    main()