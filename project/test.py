import spacy
import csv
names = []
with open("transactions.csv", "r") as file:
        reader = csv.DictReader(file)
        nlp = spacy.load("en_core_web_sm")
        for row in reader:
                transaction = row[" Transactions"]
                doc = nlp(transaction)
                for token in doc.ents:
                        if token.label_ == 'PERSON':
                                names.append(token.text)

print(*names)