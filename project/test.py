from sys import argv
from small_functions import check_commands
import spacy

nlp = spacy.load("en_core_web_sm")

doc = nlp("Sold goods")
noun = None
verbs = [verb for verb in doc if verb.pos_ == "VERB"]
noun = verbs[0].lemma_
print(noun)



