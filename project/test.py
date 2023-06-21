# Determine nouns (irrespective of actual names)
import spacy
transaction = "chris started business with cash"
nlp = spacy.load("en_core_web_sm")
doc = nlp(transaction)

for noun in doc.ents:
    print(noun.text)