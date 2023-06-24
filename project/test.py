import spacy

nlp = spacy.load("en_core_web_sm")  # Load English language model

def verb_to_noun(word):
    custom_mapping = {
        "sold": "sale"
    }

    if word in custom_mapping:
        return custom_mapping[word]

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
