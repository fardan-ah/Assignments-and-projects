import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("Purchased goods from Amanpreet")
for word in doc:
    print(f"{word.text} : {word.pos_}")