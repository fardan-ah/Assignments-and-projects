import nltk
"""
nltk.download('maxent_ne_chunker')
nltk.download('words')
"""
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
input_text = "Deposit in bank"
names = extract_person_names(input_text)
print(names)