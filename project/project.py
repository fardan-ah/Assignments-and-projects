from tabulate import tabulate as make_chart
from sys import exit
from small_functions import check_cheques, check_commands, typewriter_print
import csv
import spacy


# 'Natural language processing' library to deal with nouns, verbs etc
nlp = spacy.load("en_core_web_sm")


# Main
def main():
    user_interface()
    while True:
        break
        user_file = input("Enter a Valid csv file (type 'exit' to quit): ")
        tmp = user_file.split()

        # exit
        if user_file.lower() == "exit":
            break
        if check_commands(tmp) == False:
            continue

        journal_entries = []

        # Look for any exceptions while dealing with the file
        try:
            with open(user_file, "r") as file:
                csv_file = csv.reader(file)

                # Iterate from second row to avoid headers
                next(csv_file)

                # Date, transaction, amount variables spliited (",")
                for row in csv_file:

                    # Gets two accounts from the transaction using NLP
                    account_one, account_two = determine_accounts(row[1])

                    # Assigns debit and credit using accounting rules
                    debit, credit = account_rule(account_one, account_two, row[1].lower())
                    debit =  f"{debit}          Dr"

                    """
                    Finalize list of all transactions
                    Journal entry should be in this format:
                    |DD-MM-YY | Debit a/c          Dr | Debit_amt | Credit_amt|
                    |         | To Credit a/c         |           |           |
                    """

                    journal_entries.append([row[0], debit,"", row[2], ""])
                    journal_entries.append(["", f"To {credit}        ","", "", row[2]])
                    previous_date = None

                    if row[0] != previous_date: # Add a space line between previous, next date
                        journal_entries.append(["", "", "", ""])
                    else:
                        previous_date = row[0]

                # Tabulate the list of transactions
                print(
                    make_chart(
                        journal_entries,
                        headers=["Date", "Particulars","L/F", "Debit", "Credit"],
                        tablefmt="rounded_outline",
                    )
                )

        except FileNotFoundError:
            print("\033[1mFileNotFoundError: File does not exist\033[0m\n")
            continue

        except (IndexError, TypeError):
            print(f"\033[1m Error \033[0m: {row} \033[4mFollowing entry was not journalised!\033[0m")
            print("""
            This error might have occured due to the following reasons:\n
            1. The csv file should only include three sections
            i.e Date, Transactions, amount (Remove if are any extra commas ',')\n
            2. Nouns shouldn't start with a captial letter.\n
                """)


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
    print(f"\n\n\033[1m{make_chart(table, tablefmt='double_grid')}\033[0m\n\n \033[32m\033[1mHow it works?\033[0m\n")
    print(f"\033[32m{line}\033[0m")
    typewriter_print(f"\033[3m{make_chart(table2, headers, tablefmt='plain')}\033[0m\n")
    typewriter_print("\n\033[32m   ↓↓↓   \033[0m\n")
    typewriter_print(f"{make_chart(table3, journal_headers, tablefmt='rounded_outline')}\n")
    print(f"\033[32m{line}\033[0m")

# Determine accounts present in the transaction
def determine_accounts(user_transaction):

    # Default accounts
    account1 = "Cash a/c"
    account2 = "Cash a/c"

    verbs, nouns, proper_nouns, adpositions = get_grammer_words(user_transaction)

    # Deal with opening
    if "commenced" in verbs or "started" in verbs and "business" in nouns:
        return account1, "Capital a/c"

    # Money being deposited
    elif "deposit" in proper_nouns or "deposited" in verbs:
        return account1, "Bank a/c"

    # Purchases and sales:
    elif "purchased" in verbs or "sold" in verbs or "sales" in proper_nouns: # nlp Bug

        # Custom verbs to convert Past tense words (purchased -> Purchase a/c | sold -> Sale a/c)
        custom_verb = nlp(verbs[0])
        def_account = custom_verb[0].lemma_.replace("sell", "sale")

        if "goods" in nouns and len(proper_nouns) == 0: # The product and the seller is not mentioned.
            if check_cheques(nouns):
                return (def_account.title()+" a/c", "Bank a/c")
            else:
                return (def_account.title()+" a/c", account2)

        elif len(nouns) >= 1 and len(proper_nouns) == 0: # The product is mentioned, seller is not.
            if check_cheques(nouns):
                return (nouns[0].title()+" a/c", "Bank a/c")
            else:
                return (nouns[0].title()+" a/c", account2)

        elif "goods" in nouns and len(proper_nouns) > 0: # The product is not mentioned but the seller is.
            # Purchase on cash
            if "cash" in nouns:
                return (def_account.title()+" a/c", account1)
            # Purchase on credit
            elif check_cheques(nouns):
                return (def_account.title()+" a/c", "Bank a/c")
            else:
                return (def_account.title()+" a/c", proper_nouns[0].title()+" a/c")

        elif len(nouns) > 0 and len(proper_nouns) > 0: # The product and the seller is mentioned.
            if "cash" in nouns:
                return (nouns[0].title()+" a/c", account1)
            elif check_cheques(nouns):
                return (nouns[0].title()+" a/c", "Bank a/c")
            else:
                return (nouns[0].title()+" a/c", proper_nouns[0].title()+" a/c")

    # Payings or issuing cheques
    elif "paid" in verbs or "issued" in verbs:

        # Payments
        if "paid" in verbs: # Nouns for payments (salaries, expenses etc)
            if len(proper_nouns) >= 1:
                # Paid for 'something' to someone
                if "for" in adpositions:
                    account2 = nouns[0].title()+" a/c"
                # Paid to 'someone'
                else:
                    account2 = proper_nouns[0].title()+" a/c"
            # Paid for 'something'
            else:
                account2 = nouns[0].title()+" a/c"

        # Issuing cheque
        else: # Proper nouns for issuing cheque
            account2 = proper_nouns[0].title()+" a/c"
        if check_cheques(nouns):
            return ("Bank a/c", account2)
        else:
            return (account2, account1)

    # Drawings
    elif "withdrew" in proper_nouns or "withdrew" in verbs or "withdrawn" in verbs:

        # Withdrawing goods from business (for personal use)
        if "goods" in nouns:
            return ("Purchases a/c", "Drawings a/c")

        # Withdrawing cash from business (for personal use)
        elif "cash" in nouns:
            if "bank" in nouns:
                return ("Bank a/c", account2)
            else:
                return (account2, "Drawings a/c")
        else:
            if "bank" in nouns:
                return ("Bank a/c", "Drawings a/c")
            else:
                return (account2, "Drawings a/c")
    # Receivings
    elif "received" in verbs:
        if "interest" in nouns:
            return (account1, "Interest a/c")
        elif "amount" in nouns or "cheque" in nouns:
            if check_cheques(nouns):
                return (proper_nouns[0].title()+ " a/c", "Bank a/c")
            else:
                return (account1, proper_nouns[0])
        else:
            return (account1, proper_nouns[0])

    elif "loan" in nouns:
        return (account1, proper_nouns[0].title()+" loan a/c")

    # Clear the lists before next iteration to next transaction
    verbs.clear()
    nouns.clear()
    proper_nouns.clear()

# Determines which account rule to apply according to the transaction
def account_rule(acc_one, acc_two, statement):
    """
    Real account rule: 'Debit' what comes in and 'Credit' what goes out
    Personal account rule: 'Debit' The reciever and 'Credit' The giver
    Nominal account rule: 'Debit' All expenses and loses and 'Credit' All incomes and gains
    """
    r_words = ["purchased", "issued", "commenced", "started", "loan"]
    p_words = ["sold", "deposit", "deposited", "withdrew", "withdrawn"]
    n_words = ["paid", "received"]

    # Real and personal account rule:
    if any(word in statement for word in r_words): # returns 'acc_one' as debit, 'acc_two' as credit
        return acc_one, acc_two
    elif any(word in statement for word in p_words): # returns 'acc_two' as debit, 'acc_one' as credit
        return acc_two, acc_one

    # Nominal account rule
    elif any(word in statement for word in n_words):
        return acc_one, acc_two
    else:
        ValueError(f"There's an error in {statement}")

def get_grammer_words(s):

    # Initialize a variable with class nlp
    doc = nlp(s)

    # Get the lists of words associated with their grammer
    vb = [vb.text.lower() for vb in doc if vb.pos_ == "VERB"]
    nn = [nn.text.lower() for nn in doc if nn.pos_ == "NOUN"]
    propn = [propn.text.lower() for propn in doc if propn.pos_ == "PROPN"]
    adp = [adp.text.lower() for adp in doc if adp.pos_ == "ADP"]

    return vb, nn, propn, adp

if __name__ == "__main__":
    main()
