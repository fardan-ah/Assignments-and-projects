import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("Purchased goods for cash,")
for word in doc:
    print(f"{word.text} : {word.pos_}")