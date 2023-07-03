from tabulate import tabulate
from tqdm.notebook import tqdm
import sys
import time

# Print like typewriter
def typewriter_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

# Checks for cheque payments
def check_cheques(n):
    if "cheque" in n:
        return True
    else:
        return False

# Checks the commands
def check_commands(argument):
    # Only one argument is required from the user
    if len(argument) != 1:
        print("\033[1mInputError: Please provide one file at a time \033[0m\n")
        return False
    # Only csv file is accepted
    if not (argument[0].endswith(".csv")):
        print("\033[1mInputError: Please provide a 'csv' file\033[0m\n")
        return False


def user_interface():
    start = "Journalizer"
    table = [start]
    headers = ["Date", "Transactions", "Amount"]
    journal_headers = ["Date", "Transactions", "Debit", "Credit"]
    table2 = [["1-june-2023", "Purchased stationary", "$120"], ["2-june-2023", "Paid salaries to staff", "$5000"]]
    table3 = [["1-june-2023", "Purchase a/c    Dr", "$120", ""], ["", "    To Cash a/c", "", "$120"], ["2-june-2023", "Rent a/c    Dr", "$600", ""], ["", "    To Cash a/c", "", "$600"]]
    line = "-"*100
    instructions = [
        "This error might have occured due to the following reasons:",
        "1. The csv file should only include three sections",
        "i.e Date, Transactions, amount (Remove if are any extra commas ',')",
        "2. Nouns shouldn't start with a captial letter."
    ]

    # Journalizer logo
    print(f"\n\n\033[1m{tabulate(table, tablefmt='double_grid')}\033[0m\n\n")

    # Ask user to begin
    if input("Press 'E + Enter' to start : ").lower() == 'e':
        print("\n\033[32m\033[1mHow it works?\033[0m\n")
        print(f"\033[32m{line}\033[0m")

        # Before journalizing
        typewriter_print(f"\033[3m{tabulate(table2, headers, tablefmt='plain')}\033[0m\n")
        typewriter_print("\n\033[32m   ↓↓↓   \033[0m\n")

        # After journalizing
        typewriter_print(f"{tabulate(table3, journal_headers, tablefmt='rounded_outline')}\n")
        print(f"\033[32m{line}\033[0m")

    if input("Press 'G + Enter' to read the guidelines or 'S + Enter' to start journalizing: ").lower() == 'g':
        print("\n\033[32m\033[1mPlease follow these guidelines while making your transaction list.\033[0m\n")
        print(f"\033[32m{line}\033[0m")
        print("\n1. The csv file should only include three sections i.e Date, Transactions, amount (Remove if, there are any extra commas ',')\n2. nouns shouldn't start with a capital letter.\n\n")
        print(f"\033[32m{line}\033[0m")

    for i in tqdm(range(15)):
        time.sleep(1)