from random import randint

# Level should be positive
def main():
    while True:
        try:
            level = int(input("Level: "))
            
            if abs(level):
                break
        except ValueError:
            pass

rand_num = randint(1, level)

# Guess should be positive
def guess(str):
    while True:
        try:
            guess = int(input("Guess: "))
            if abs(guess):
                break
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