import spacy
from project import get_grammer_words
from project.custom_functions import check_cheques
def main():
    print(ok())
def ok():
    nlp = spacy.load("en_core_web_sm")
    st = input("St: ")
    doc = nlp(st)
    a = 0
    verbs, nouns, proper_nouns = get_grammer_words(st)
    for word in doc:
        print(f"{word.text} : {word.pos_}")

    account1 = "Cash a/c"
    account2 = "Cash a/c"

    """
    if "withdrew" or "withdrawn" in verbs:
        if "goods" in nouns:
            return (account1.replace(account1, "Drawings a/c"), account2.replace(account2, "Purchases a/c"))
        elif "cash" or "amount" in nouns:
            return (account1.replace(account1, "Drawings a/c"), account2)
    """
    return (account1, "Drawings a/c")
main()