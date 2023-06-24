"""
from sys import argv
from small_functions import check_commands
import spacy

nlp = spacy.load("en_core_web_sm")

doc = nlp("Sold goods")
noun = None
verbs = [verb for verb in doc if verb.pos_ == "VERB"]
noun = verbs[0].lemma_
print(noun)
"""
import spacy

nlp = spacy.load("en_core_web_sm")  # Load English language model

def verb_to_noun(word):
    doc = nlp(word)
    noun = None

    for token in doc:
        if token.pos_ == "VERB":
            noun = token.lemma_
            break

    return noun

# Example usage
verb = "sold"
noun = verb_to_noun(verb)
print(noun)









