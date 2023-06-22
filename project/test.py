# Determine nouns (irrespective of actual names)

import spacy
import csv

nlp = spacy.load("en_core_web_sm")

def determine_accounts(transac):
# Initialize a variable with class nlp
    doc = nlp(transac)

    # The default accounts are
    account1 = "Cash a/c"
    account2 = "Cash a/c"

    # Get the lists of words associated with their grammer
    verb = [verbs.text.lower() for verbs in doc if verbs.pos_ == "VERB"]
    noun = [nouns.text.lower() for nouns in doc if nouns.pos_ == "NOUN"]
    proper_nouns = [propn.text.lower() for propn in doc if propn.pos_ == "PROPN"]

    # Deal with opening
    if "commenced" or "started" in verb and "business" in noun:
        print("Frist condition:")
        print(account1, account2.replace("Cash a/c", "Capital a/c"))

    # Deal with rest of the transaction based on their things
    if "deposit" in proper_nouns:
        print("second condition:")
        print(account1, account2.replace(account2, noun[0].title() + " a/c"))
    # Deal with finish/last transaction

def main():
    with open("transactions.csv", "r") as file:
            csv_file = csv.reader(file)

            # Iterate from second row to avoid headers
            next(csv_file)
            n = 0

            # Date, transaction, amount variables spliited (",")
            for row in csv_file:
                n += 1
                # row is a list which will unpacks/assignes to the three following variables
                date, transaction, amount = row

                # Gets two accounts from the transaction using NLP
                determine_accounts(transaction)

                if n == 2:
                     break
        #for grammer in doc:
           # print(f"{grammer.text} is : {grammer.pos_}")

"""
assign propn, verbs and nouns
if verb in [commenced, started] and noun == business:
    return Cash a/c, Capital a/c
"""


# Types of accounts
"""
cash a/c
capital a/c
bank a/c
purchases a/c
sales a/c
furniture a/c
Drawings a/c
"""
main()