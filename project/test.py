import spacy
nlp = spacy.load("en_core_web_sm")
transaction = "Sold goods to Chris Purchased goods from Amanpreet"

doc = nlp(transaction)

for token in doc.ents:
        if token.label_ == 'PERSON':
                print(token.text)