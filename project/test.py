import nltk

def extract_living_names(text):
    # Tokenization
    tokens = nltk.word_tokenize(text)

    # POS tagging
    tagged_tokens = nltk.pos_tag(tokens)

    named_entities = nltk.ne_chunk(tagged_tokens, binary=False)

    living_names = []

    for entity in named_entities:
        if isinstance(entity, nltk.tree.Tree) and entity.label() == 'PERSON':
            living_names.append(' '.join([leaf[0] for leaf in entity.leaves()]))
        else:
            word, pos = entity
            if pos.startswith('NN') and nltk.corpus.wordnet.synsets(word, pos=nltk.corpus.wordnet.NOUN):
                living_names.append(word)

    return living_names


def extract_nonliving_names(text):
    # Tokenization
    tokens = nltk.word_tokenize(text)

    # POS tagging
    tagged_tokens = nltk.pos_tag(tokens)

    named_entities = nltk.ne_chunk(tagged_tokens, binary=False)

    nonliving_names = []

    for entity in named_entities:
        if isinstance(entity, nltk.tree.Tree) and entity.label() == 'ORGANIZATION':
            nonliving_names.append(' '.join([leaf[0] for leaf in entity.leaves()]))
        else:
            word, pos = entity
            if pos.startswith('NN') and nltk.corpus.wordnet.synsets(word, pos=nltk.corpus.wordnet.NOUN):
                nonliving_names.append(word)

    return nonliving_names


# Example usage
input_text = "Chris started a business. Lions are beautiful animals."
living = extract_living_names(input_text)
nonliving = extract_nonliving_names(input_text)

print("Living Names:", living)
print("Non-living Names:", nonliving)
