
from sys import argv
from small_functions import check_commands
import spacy

nlp = spacy.load("en_core_web_sm")

doc = nlp("sold goods")
verbs = [verb for verb in doc if verb.pos_ == "VERB"]
custom_mapping = {
    "sold" : "sales",
    "purchased" : "purchases",
}
if verbs[0] in custom_mapping:
    verbs[0] = custom_mapping[verbs[0]]

print(verbs[0].lemma_)



