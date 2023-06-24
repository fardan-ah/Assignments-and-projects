
from sys import argv
from small_functions import check_commands
import spacy

ir_verb = {
    "sell" : "sale"
}
nlp = spacy.load("en_core_web_sm")

doc = nlp("Sold goods")
verbs = [verb for verb in doc if verb.pos_ == "VERB"]

print(verbs[0].lemma_)



