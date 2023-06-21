import spacy

def extract_living_nonliving_names(text):
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)

    living_names = []
    nonliving_names = []

    for chunk in doc.noun_chunks:
        if chunk.root.dep_ == "nsubj" and chunk.root.head.pos_ == "VERB":
            living_names.append(chunk.text)
        else:
            nonliving_names.append(chunk.text)

    return living_names, nonliving_names

# Example usage
input_text = "Chris started a business. Lions are beautiful animals."
living, nonliving = extract_living_nonliving_names(input_text)
print("Living Names:", living)
print("Non-living Names:", nonliving)
