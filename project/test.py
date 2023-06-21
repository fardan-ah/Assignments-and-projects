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

def extract_person_names(text):
    # Tokenization
    tokens = nltk.word_tokenize(text)

    # POS tagging
    tagged_tokens = nltk.pos_tag(tokens)

    # NER tagging
    named_entities = nltk.ne_chunk(tagged_tokens, binary=False)

    person_names = []
    for entity in named_entities:
        if isinstance(entity, nltk.tree.Tree) and entity.label() == 'PERSON':
            person_names.append(' '.join([leaf[0] for leaf in entity.leaves()]))

    return person_names

# Example usage
input_text = "Chris started business with cash Deposit in bank and Matthew Purchased goods for cash. Harry Sold goods for cash."
names = extract_person_names(input_text)
print(names)
