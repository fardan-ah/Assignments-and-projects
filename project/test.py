import nltk
transaction = "Bhanu started business with cash"


def extract_nouns(text):
    # Tokenization
    tokens = nltk.word_tokenize(text)

    # POS tagging
    tagged_tokens = nltk.pos_tag(tokens)

    # Noun extraction
    nouns = [token for token, pos in tagged_tokens if pos.startswith('NN')]

    return nouns

# Example usage
nouns = extract_nouns(transaction)
print(*nouns)