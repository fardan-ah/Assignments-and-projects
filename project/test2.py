import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("Purchased goods for cash")
proper_nouns = [propn.text.lower() for propn in doc if propn.pos_ == "PROPN"]
for word in doc:
    print(f"{word.text} : {word.pos_}")