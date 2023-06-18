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

            # Iterate from second row to avoid headers
            next(csv_file)

            # Date, transaction, amount variables spliited (",")
            for row in csv_file:
                # row is a list which will unpack/assigned to three following variables
                date, transaction, amount = row

                # Gets two accounts from the transaction using NLP
                account_one, account_two = determine_accounts(transaction)

                # Assigns debit and credit using accounting rules
                """
                :return: dr
                """
                journal = account_rule(account_one, account_two)

                transactions = []
                transactions.append(date, journal, amount)

            # Tabulate the list of transactions
            print(make_chart(transactions, headers=["Date", "Particulars", "Debit", "Credit"], tablefmt="rounded_outline"))


    except FileNotFoundError:
        print("File does not exist")
        exit(1)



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

# Determine accounts present in the transaction
def determine_accounts():
    ...
    # Deal with opening
    # Deal with rest of the transaction based on their things
    # Deal with finish/last transaction

# Determines which account rule to apply according to the transaction
def account_rule(one, two):
    # First check if it follows Nominal account rule
    # elif real and personal