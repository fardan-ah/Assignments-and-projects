# Determine nouns (irrespective of actual names)
"""
import spacy
transaction = "Chris started a business. Lions are beautiful animals."
nlp = spacy.load("en_core_web_sm")
doc = nlp(transaction)

for noun in doc.ents:
    if noun.label_ == "PERSON":
        print(noun.text)
    elif noun.label_ == "ORG":
        print(noun.text)
    print("Nah")
"""

import nltk

def extract_living_nonliving_names(text):
    # Tokenization
    tokens = nltk.word_tokenize(text)

    # POS tagging
    tagged_tokens = nltk.pos_tag(tokens)

    named_entities = nltk.ne_chunk(tagged_tokens, binary=False)

    living_names = []
    nonliving_names = []

    for entity in named_entities:
        if isinstance(entity, nltk.tree.Tree) and entity.label() == 'PERSON':
            living_names.append(' '.join([leaf[0] for leaf in entity.leaves()]))
        elif isinstance(entity, nltk.tree.Tree) and entity.label() == 'ORGANIZATION':
            nonliving_names.append(' '.join([leaf[0] for leaf in entity.leaves()]))
        else:
            word = entity[0]
            if nltk.corpus.wordnet.synsets(word, pos=nltk.corpus.wordnet.NOUN):
                living_names.append(word)
            else:
                nonliving_names.append(word)

    return living_names, nonliving_names

# Example usage
input_text = "Purchased goods for cash"
living, nonliving = extract_living_nonliving_names(input_text)
print("Living Names:", living)
print("Non-living Names:", nonliving)

