# Max 10 questions
# 3 levels and prompt again(n)
# x + y with n digits
# three tries (eee)
from random import randint


def main():
    score = 0
    error = 0
    level = get_level()
    for _ in range(10):
        try:
            x, y = generate_integer(level)

            # Prompt same question for incorrect answer
            while True:
                answer = int(input(f"{x} + {y} = "))
                if answer == x + y:
                    score += 1
                    error = error - error
                    break
                elif answer != x + y:
                    error += 1
                    print("EEE")
                if error == 3:
                    error = error - error
                    print(f"{x} + {y} = {x + y}")
                    break
        except ValueError:
            pass
    print(f"Score: {score}")


def get_level():
    while True:
        try:
            l = int(input("Level: "))
            if l in [1, 2, 3]:
                return l
            else:
                pass
        except ValueError:
            pass

def generate_integer(level):
    if level == 1:
        return randint(0, 9), randint(0, 9)
    elif level == 2:
        return randint(10, 99), randint(10, 99)
    elif level == 3:
        return randint(100, 999), randint(100, 999)


if __name__ == "__main__":
    main()