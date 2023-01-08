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
    quarters = 0
    min_one = 0.25, max_one = 0.49
    min_two = 0.50, max_two = 0.74
    min_three = 0.75, max_three = 1.00
    # Check if the change (in dollars) is greater than 0.25
    for i in range(p):
        if p >= min_one:
            if p <= max_one:
                quarters+=1
                return quarters
            else:
                min = min + 0.25
                max = max + 
        if p >= min_two:
            if p <= max_two:
                quarters+=2
                return quarters
        if p >= min_three:
            if p <= max_three:
                quarters+=3
                return quarters
        else:
            quarters+=4
            min_one+=1
            max_one+=1
            min_two+=1
            max_two+=1
            min_three+=1
            max_three+=1

# dimes = 10 cents
def cal_dimes(q):


# nickels = 5 cents
def cal_nickels(r):


# pennies = 1 cents
def cal_pennies(s):