import spacy
from project import get_grammer_words
from small_functions import check_cheques

nlp = spacy.load("en_core_web_sm")
doc = nlp("Purchased machinery from Ajay Engineering company Payment made by cheque")

verbs, nouns, proper_nouns = get_grammer_words("Purchased machinery from Ajay Engineering company Payment made by cheque")
for word in doc:
    print(f"{word.text} : {word.pos_}")

account1 = "Cash a/c"
account2 = "Cash a/c"

if "purchased" in verbs:
        if "goods" in nouns and len(proper_nouns) == 0: # The product and the seller is not mentioned.
            print(account1.replace(account1, "Purchases a/c"), account2)

        elif len(nouns) >= 1 and len(proper_nouns) == 0: # The product is mentioned, seller is not.
            print(account1.replace(account1, nouns[0].title()+" a/c"), account2)

        elif "goods" in nouns and len(proper_nouns) > 0: # The product is not mentioned but the seller is.
            if check_cheques(nouns):
                print(account1.replace(account1, "Bank a/c").title()+" a/c", account2.replace(account1, "Purchases a/c"))
            else:
                print(account1.replace(account1, proper_nouns[0]).title()+" a/c", account2.replace(account1, "Purchases a/c"))

        elif len(nouns) > 0 and len(proper_nouns) > 0: # The product and seller mentioned.
            if check_cheques(nouns):
                print(account1.replace(account1, proper_nouns[0]).title()+" a/c", account2.replace(account1, nouns[0].title()+" a/c"))
            else:
                print(account1.replace(account1, proper_nouns[0]).title()+" a/c", account2.replace(account1, nouns[0].title()+" a/c"))