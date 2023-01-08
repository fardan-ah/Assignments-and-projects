# TODO
from cs50 import get_float

def main():
    change = get_change()

    # Calculate the no. of quarters


    quarter = cal_quarters(change)
    change = int(change*100) - quarter * 25

    # Calculate the no. of dimes

    dimes = cal_dimes(change)
    change = change - dimes * 10

    # Calculate the no. of nickels
    nickels = cal_nickels(change)
    change = change - nickels * 5

    # Calculate the no. of pennies
    pennies = cal_pennies(change)
    change = change - pennies * 1

    #Add the coins
    coins = quarter + dimes + nickels + pennies

    # Print the amount of change
    print(f"{coins}")



# Function to check if the user provides a non negative number
def get_change():
    while True:
        amount = get_float("Change owed: ", end="")
        if amount > -1:
            return amount

# quraters = 25 cents
def cal_quarters(p):
    quarters = 0
    min = 0.25, max = 0.49

    # Iterate quarter with 4 for each dollar
    for i in range(p):
        if p >= min:
            if p <= max:
                quarters+=1
                return quarters
            else:
                min = min + 0.25
                max = max + 0.25
        if p >= min:
            if p <= max:
                quarters+=2
                return quarters
            else:
            min = min + 0.25
            max = max + 0.25
        if p >= min:
            if p <= max:
                quarters+=3
                return quarters
            else:
                min = min + 0.25
                max = max + 0.25
        else:
            quarters+=4
    return 0

# dimes = 10 cents
def cal_dimes(q):
    dimes=10, min = 11, max = 19
    if q >= 10:
        if q <= max:
            return 1
    else:
        for i in range(q-3):
            if q >= dimes*2:
                if q <= dimes + max:
                    i-=3
                    return i
                else:
                    dimes+=10
         return 0


# nickels = 5 cents
def cal_nickels(r):


# pennies = 1 cents
def cal_pennies(s):


main()