
from sys import argv
from small_functions import check_commands
import spacy

nlp = spacy.load("en_core_web_sm")

doc = nlp("sold goods")
verbs = [verb for verb in doc if verb.pos_ == "VERB"]
word = verbs[0]
custom_mapping = {
    "sold" : "sales",
    "purchased" : "purchases",
}
if word in custom_mapping:
    return custom_mapping[word]

print(verbs[0].lemma_)



