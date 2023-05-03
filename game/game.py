from random import randint


def main():
    level = levelispos()
    rand_num = randint(1, level)

    while True:
        guess = guessispos()
        print(rand_num, guess)
        if print(rand_num, guess) == 1:
            pass
        else:
            break


# Level should be positive
def levelispos():
    while True:
        try:
            level = int(input("Level: "))
            if level.isdigit() and level > 0:
                return level
        except ValueError:
            pass


# Guess should be positive
def guessispos():
    while True:
        try:
            guess = int(input("Guess: "))
            if guess.isdigit() and guess > 0:
                return guess
        except ValueError:
            pass

# Print the output
def print(tmp, choice):
    if choice < tmp:
        print("Too small!")
        return 1
    elif choice > tmp:
        print("Too large!")
        return 1
    else:
        print("Just right!")
        return 0

main()