import spacy
nlp = spacy.load("en_core_web_sm")
transaction = "Bhanu started business with cash Deposit in bank Purchased goods for cash Sold goods for cash Purchased furniture and paid by cheque Sold goods to Aravind"

doc = nlp(transaction)

for token in doc.ents:
        if token.label_ == 'PERSON':
                print(token.text)