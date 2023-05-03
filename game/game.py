from random import randint

# Level should be positive
def main():
    level = level()
    while True:
        guess = guess()
        


def level():
    while True:
        try:
            level = int(input("Level: "))
            if abs(level):
                return level
        except ValueError:
            pass

rand_num = randint(1, level)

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
def print():
    if guess < rand_num:
        print("Too small!")
    elif guess > rand_num:
        print("Too large!")
    else:
        print("Just right!")

# Is a positive integer
def is_abs(string):
    if abs(string):
        True
    else:
        False