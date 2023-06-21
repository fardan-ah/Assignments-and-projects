# Determine nouns (irrespective of actual names)
import spacy
transaction = "Chris started a business. Lions are beautiful animals."
nlp = spacy.load("en_core_web_sm")
doc = nlp(transaction)

for noun in doc.ents:
    if noun.label_ == "PERSON":
        print(noun.text)
    elif noun.label_ == "ORG":
        print(noun.text)
    print("Nah")