import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("Purchased furniture and paid by cheque")
proper_nouns = [propn.text.lower() for propn in doc if propn.pos_ == "PROPN"]
for word in doc:
    print(f"{word.text} : {word.pos_}")
if proper_nouns == None:
    print("Success")