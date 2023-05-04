# Max 10 questions
# 3 levels and prompt again(n)
# x + y with n digits
# three tries (eee)
import random


def main():
    level = get_level()
    x, y = generate_integer(level)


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
    if level == 1:
        return choice(0, 9) and choice(0, 9)
    elif level == 2:
        return  = choice(10, 99) and choice(10, 99)
    elif level == 3:
        return  = choice(100, 999) and choice(100, 999)


if __name__ == "__main__":
    main()