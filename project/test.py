import spacy
nlp = spacy.load("en_core_web_sm")
transaction = "Chris started business with cash Deposit in bank and mathew Purchased goods for cash harry Sold goods for cash mohammed Purchased furniture and paid by cheque singh Sold goods to Aravind"

doc = nlp(transaction)

for token in doc.ents:
        if token.label_ == 'PERSON':
                print(token.text)