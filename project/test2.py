import spacy
from project import get_grammer_words
from small_functions import check_cheques

nlp = spacy.load("en_core_web_sm")
doc = nlp("Purchased machinery from Ajay Engineering company Payment made by cheque")

verbs, nouns, proper_nouns = get_grammer_words("Sold machinery from Ajay Engineering company Payment made by cheque")
#for word in doc:
    #print(f"{word.text} : {word.pos_}")

account1 = "Cash a/c"
account2 = "Cash a/c"

if "purchased" or "sold" in verbs:
        if "goods" in nouns and len(proper_nouns) == 0: # The product and the seller is not mentioned.
            verbs[0] = verbs[0].lemma_.replace("sell", "sale")
            print(account1.replace(account1, verbs[0].title()),account2)
            print(verbs[0].lemma_.replace("sell", "sale"))