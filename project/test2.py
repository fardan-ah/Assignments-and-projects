import spacy
from project import get_grammer_words
from small_functions import check_cheques

nlp = spacy.load("en_core_web_sm")
doc = nlp("purchased goods from  company Payment made by cheque")

verbs, nouns, proper_nouns = get_grammer_words("purchased goods from  company  made by cheque")
for word in doc:
    print(f"{word.text} : {word.pos_}")

account1 = "Cash a/c"
account2 = "Cash a/c"

custom_verb = [v for v in doc if v.pos_=="VERB"]
if "purchased" or "sold" in verbs:
        custom_verbs = [v for v in doc if v.pos_ == "VERB"]

        if "goods" in nouns and len(proper_nouns) == 0: # The product and the seller is not mentioned.
            print(account1.replace(account1, custom_verbs[0].lemma_.title().replace("sell", "sold")),account2)

        elif len(nouns) >= 1 and len(proper_nouns) == 0: # The product is mentioned, seller is not.
            print(account1.replace(account1, nouns[0].title()+" a/c"), account2)

        elif "goods" in nouns and len(proper_nouns) > 0: # The product is not mentioned but the seller is.
            if check_cheques(nouns):
                print(account1.replace(account1, "Bank a/c"),
                      account2.replace(account1, custom_verbs[0].lemma_.title().replace("sell", "sold")))
            else:
                print(account1.replace(account1, proper_nouns[0]).title()+" a/c",
                      account2.replace(account1, custom_verbs[0].lemma_.title().replace("sell", "sold")))

        elif len(nouns) > 0 and len(proper_nouns) > 0: # The product and the seller is mentioned.
            if check_cheques(nouns):
                print(account1.replace(account1, "Bank a/c"),
                account2.replace(account1, nouns[0].title()+" a/c"))
            else:
                print(account1.replace(account1, proper_nouns[0]).title()+" a/c",
                account2.replace(account1, nouns[0].title()+" a/c"))
