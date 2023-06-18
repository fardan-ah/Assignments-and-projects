from random import randint
import sys


def main():
    level = levelispos()
    while True:
        rand_num = randint(1, level)
        guess = guessispos()
        if prints(rand_num, guess) == 1:
            pass
        else:
            sys.exit()


# Level should be positive
def levelispos():
    while True:
        try:
            level = int(input("Level: "))
            if level > 0:
                return level
        except ValueError:
            pass


# Guess should be positive
def guessispos():
    while True:
        try:
            guess = int(input("Guess: "))
            if guess > 0:
                return guess
        except ValueError:
            pass

# Print the output
def prints(choice, rand):
    if choice > rand:
        print("Too small!")
        return 1
    elif choice < rand:
        print("Too large!")
        return 1
    elif choice == rand:
        print("Just right!")
        return 0

main()