# TODO
from cs50 import get_float


def main():
    change = get_change()

    # Calculate the no. of quarters
    quarter = cal_quarters(change)
    change = change - quarter * 25

    # Calculate the no. of dimes
    dimes = cal_dimes(change)
    change = change - dimes * 10

    # Calculate the no. of nickels
    nickels = cal_nickels(change)
    change = change - nickels * 5

    # Calculate the no. of pennies
    pennies = cal_pennies(change)
    change = change - pennies * 1

    # Add the coins
    coins = quarter + dimes + nickels + pennies

    # Print the amount of change
    print(f"{coins}")


# Function to check if the user provides a non negative number
def get_change():
    while True:
        amount = int(get_float("Change owed: ") * 100)
        if amount > -1:
            return amount

# Calculate no. of quarters


def cal_quarters(p):
    min = 0
    max = 24

    # Iterate quarter with 4 for each dollar
    for i in range(p):
        if p >= min:
            if p <= max:
                return i
            else:
                min = min + 25
                max = max + 25

    return 0

# Calculate no. of dimes


def cal_dimes(q):
    dimes = 10
    min = 10
    max = 19
    # If the change is less than 19 or even 10
    if q <= max:
        if q >= 10:
            return 1
        else:
            return 0
    # If the change is more than 20
    else:
        for i in range(q):
            if q >= dimes + min:
                if q <= dimes + max:
                    i += 2
                    return i
                else:
                    dimes += 10


# Calculate no. of nickels


def cal_nickels(r):
    nickels = 5
    min = 5
    max = 9
    # If the change is less than 19 or even 10
    if r <= max:
        if r >= min:
            return 1
        else:
            return 0
    # If the change is more than 20
    else:
        for i in range(r):
            if r >= nickels + min:
                if r <= nickels + max:
                    i += 2
                    return i
                else:
                    nickels += 5


# Calculate no. of pennies


def cal_pennies(s):
    for pennies in range(s):
        if pennies + 1 == s:
            pennies += 1
            return pennies
    return 0


main()