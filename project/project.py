from tabulate import tabulate as make_chart
from sys import exit, argv
import csv
import spacy

# 'Natural language processing' library to deal with nouns, verbs etc
nlp = spacy.load("en_core_web_sm")


# Main
def main():
    if check_commands() == False:
        exit(1)

    journal_entries = []

    # Look for any exceptions while dealing with the file
    try:
        with open(argv[1], "r") as file:
            csv_file = csv.reader(file)

            # Iterate from second row to avoid headers
            next(csv_file)

            # Date, transaction, amount variables spliited (",")
            for row in csv_file:
                # row is a list which will unpacks/assignes to the three following variables
                date, transaction, amount = row

                # Gets two accounts from the transaction using NLP
                account_one, account_two = determine_accounts(transaction)

                # Assigns debit and credit using accounting rules
                debit, credit = account_rule(account_one, account_two)

                """
                Finalize list of all transactions
                Journal entry should be in this format:
                DD-MM-YY | Debit a/c          Dr To Credit a/c | Debit_amt | Credit_amt
                """
                journal_entry = date, f"{debit}          Dr To {credit}", amount, amount
                journal_entries.append(journal_entry)

            # Tabulate the list of transactions
            print(
                make_chart(
                    journal_entries,
                    headers=["Date", "Particulars", "Debit", "Credit"],
                    tablefmt="heavy_outline",
                )
            )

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
    if not (argv[1].endswith(".csv")):
        print("Program accepts only a csv file")
        return False


# Determine accounts present in the transaction
def determine_accounts(user_transaction):
    # Initialize a variable with class nlp
    doc = nlp(user_transaction)

    # The default accounts are
    account1 = "Cash a/c"
    account2 = "Cash a/c"

    # Get the lists of words associated with their grammer
    verbs = [verbs.text.lower() for verbs in doc if verbs.pos_ == "VERB"]
    nouns = [nouns.text.lower() for nouns in doc if nouns.pos_ == "NOUN"]
    proper_nouns = [propn.text.lower() for propn in doc if propn.pos_ == "PROPN"]

    # Deal with opening
    if "commenced" or "started" in verbs and "business" in nouns:
        return account1, account2.replace("Cash a/c", "Capital a/c")

    # Money being deposited somewhere
    elif "deposit" in proper_nouns:
        return account1, account2.replace(account2, noun[0].title() + " a/c")

    # Purchases:
    elif "purchased" in verbs:
        # The product and the seller is not mentioned
        if "goods" in nouns and len(proper_nouns) == 0:
            return account1.replace(account1, "Purchases a/c"), account2
    # Deal with finish/last transaction


# Determines which account rule to apply according to the transaction
def account_rule(one, two):
    return "Cash a/c", "bank a/c"
    # First check if it follows Nominal account rule
    # elif real and personal


main()
