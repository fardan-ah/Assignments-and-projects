# Determine nouns (irrespective of actual names)

import spacy
import csv

nlp = spacy.load("en_core_web_sm")

with open("transactions.csv", "r") as f:
    account1 = "cash a/c"
    account2 = "cash a/c"
    reader = csv.DictReader(f)
    n = 0
    for row in reader:
        n += 1
        transaction = row[" Transactions"]
        doc = nlp(transaction)
        if n == 3:
            break

        for word in doc:
            #if word.pos_ == "PROPN":
                #print(word.text)
            if word.pos_ in ["PROPN", "VERB", "NOUN"]:
                print(f"{n}{word.pos_} : {word.text}")
                print()
            elif word.text == "deposit":
                print(account1, account2.replace(account2, noun))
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