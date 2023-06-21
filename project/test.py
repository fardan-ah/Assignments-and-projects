import neospacy

def extract_indian_names(text):
    nlp = neospacy.load()
    doc = nlp(text)

    indian_names = []

    for entity in doc.ents:
        if entity.label_ == "PERSON":
            indian_names.append(entity.text)

    return indian_names

# Example usage
input_text = "Chris started a business. Lions are beautiful animals. Aravind and Singh are common Indian names."
indian_names = extract_indian_names(input_text)
print("Indian Names:", *indian_names)
