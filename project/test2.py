import spacy
from project import get_grammer_words
from small_functions import check_cheques

nlp = spacy.load("en_core_web_sm")
st = input("St: ")
doc = nlp(st)

verbs, nouns, proper_nouns = get_grammer_words(st)
for word in doc:
    print(f"{word.text} : {word.pos_}")

account1 = "Cash a/c"
account2 = "Cash a/c"

if "paid" or "issued" in verbs:
    if "paid"
    if check_cheques(nouns):
        print(account1.replace(account1, "Bank a/c"), nouns[0].title()+" a/c")
    else:
        print(account1, nouns[0].title()+" a/c")
