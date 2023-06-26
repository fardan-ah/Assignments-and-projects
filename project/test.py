"""
from sys import argv
from small_functions import check_commands
import spacy

nlp = spacy.load("en_core_web_sm")
cmap = {
    "sold" : "sale",
    "purchased" : "purchase"
}
doc = nlp("sold goods")

verbs = [verb for verb in doc if verb.pos_ == "VERB"]

print(verbs[0].lemma_.replace("sell", "sale"))
print(type(verbs[0]))
"""

account1 = "cash"
account1 = "cash"

print(account1.replace( "Bank a/c"))