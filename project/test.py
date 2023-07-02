
from sys import argv
from project.custom_functions import check_commands
import spacy

nlp = spacy.load("en_core_web_sm")
cmap = {
    "sold" : "sale",
    "purchased" : "purchase"
}
doc = nlp(" Paid telephone chargers")

for words in doc:
    print(f"{words.text} :{words.pos_}")
