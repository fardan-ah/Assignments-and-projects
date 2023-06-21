import spacy

def extract_living_nonliving_names(text):
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)

    living_names = []
    nonliving_names = []

    for entity in doc.ents:
        if entity.label_ == "PERSON":
            living_names.append(entity.text)
        elif entity.label_ == "ORG":
            nonliving_names.append(entity.text)

    return living_names, nonliving_names

# Example usage
input_text = "Chris started a business. Lions are beautiful animals."
living, nonliving = extract_living_nonliving_names(input_text)
print("Living Names:", living)
print("Non-living Names:", nonliving)
