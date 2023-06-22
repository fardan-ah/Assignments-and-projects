import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("Purchased furniture and paid by cheque")
for word in doc:
    print(f"{word.text} : {word.pos_}")
