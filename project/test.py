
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
for i in cmap:
    print(str(verbs[0]).replace(i(verbs[0])))


