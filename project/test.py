# Determine nouns (irrespective of actual names)
import spacy
transaction = "Paid for stationary and salaries to staff"
nlp = spacy.load("en_core_web_sm")
doc = nlp(transaction)

for noun in doc.ents:
    print(noun.text)