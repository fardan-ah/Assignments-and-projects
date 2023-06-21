import nltk
transaction = "Chris started business with cash Deposit in bank and mathew Purchased goods for cash harry Sold goods for cash mohammed Purchased furniture and paid by cheque singh Sold goods to Aravind"
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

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
print(nouns)