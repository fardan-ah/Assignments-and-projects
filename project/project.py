from tabulate import tabulate as make_chart
from sys import exit, argv
import csv

# Main
def main():
    if check_commands() == False:
        exit(1)

    # Look for any exceptions while dealing with the file
    try:
        with open(argv[1], "r") as file:
            csv_file = csv.reader(file)

            header = next(csv_file)

            # Date, transaction, amount variables spliited (",")
            for row in csv_file:
                date, transaction, amount = str(row).split(",")
    except FileNotFoundError:
        print("File does not exist")
        exit(1)


    # account1, account2 = account function(transaction)
    # debit, credit = Account_rule(account1, account2)
    # transactions = []
    # transactions.append(print(tabulate(list, headers=["Date", "Transaction", "Amount"], tablefmt="rounded_outline")))
    # Tabulate

# Checks the commands
def check_commands():
    # Only one argument is required from the user
    if len(argv) != 2:
        print("Usage: Python_file file.csv")
        return False
    # Only csv file is accepted
    if not(argv[1].endswith(".csv")):
        print("Program only a csv file")
        return False

# Account function
    # Deal with opening
    # Deal with rest of the transaction based on their things
    # Deal with finish/last transaction

# Account_rule
    # First check if it follows Nominal account rule
    # elif real and personal