from random import randint

level = levelispos()
rand_num = randint(1, level)

def main():
    while True:
        guess = guess()
        print(guess)
        if print() == 1:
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
def guess():
    while True:
        try:
            guess = int(input("Guess: "))
            if abs(guess):
                return guess
        except ValueError:
            pass

# Print the output
def print(tmp):
    if tmp < rand_num:
        print("Too small!")
        return 1
    elif tmp > rand_num:
        print("Too large!")
        return 1
    else:
        print("Just right!")
        return 0

main()