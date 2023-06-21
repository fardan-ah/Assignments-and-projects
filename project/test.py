# Determine nouns (irrespective of actual names)
import spacy
transaction = "Deposit in bank"
nlp = spacy.load("en_core_web_sm")
doc = nlp(transaction)

for noun in doc.ents:
    if noun.label_ == "PERSON":
        print(noun.text)
    elif noun.label_ == "ORG":
        print(noun.text)
    else:
        print("Nah")