from random import randint


def main():
    level = levelispos()
    rand_num = randint(1, level)

    while True:
        guess = guessispos()
        print(rand_num)
        if print(rand_num) == 1:
            pass
        else:
            break


# Level should be positive
def levelispos():
    while True:
        try:
            level = int(input("Level: "))
            if abs(level):
                return level
        except ValueError:
            pass


# Guess should be positive
def guessispos():
    while True:
        try:
            guess = int(input("Guess: "))
            if abs(guess):
                return guess
        except ValueError:
            pass

# Print the output
def print(tmp):
    if guess < tmp:
        print("Too small!")
        return 1
    elif guess > tmp:
        print("Too large!")
        return 1
    else:
        print("Just right!")
        return 0

main()