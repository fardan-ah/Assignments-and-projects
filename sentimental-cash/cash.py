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

    # Print the amount of change
    print(f"{change}")



# Function to check if the user provides a non negative number
def get_change():
    while True:
        amount = get_float("Change owed: ", end="")
        if amount > -1:
            return amount

# quraters = 25 cents
def cal_quarters(p):
    q = 0.25, max = 0.49

    # Check if the change (in dollars) is greater than 0.25
    if p >= q:
        if p <= max:
            return 1
        else:
            for i in range(p):
                if p >= q:
                    if p <= max:
                        return i += 1

    # If the change (in dollars) is Less than 0.25
    else:
        return 0


# dimes = 10 cents
def cal_dimes(q):


# nickels = 5 cents
def cal_nickels(r):


# pennies = 1 cents
def cal_pennies(s):