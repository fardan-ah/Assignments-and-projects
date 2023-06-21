# Determine nouns (irrespective of actual names)

import spacy
transaction = "Paid for stationary and salaries to staff"
nlp = spacy.load("en_core_web_sm")
doc = nlp(transaction)

for noun in doc.ents:
    if noun.label_ == "PERSON":
        print(noun.text)
    elif noun.label_ == "ORG":
        print(noun.text)
    print("Nah")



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