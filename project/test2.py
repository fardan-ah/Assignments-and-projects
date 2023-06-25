import spacy
from project import get_grammer_words
from small_functions import check_cheques
def main():
    print(ok())
def ok():
    nlp = spacy.load("en_core_web_sm")
    st = input("St: ")
    doc = nlp(st)

    verbs, nouns, proper_nouns = get_grammer_words(st)
    for word in doc:
        print(f"{word.text} : {word.pos_}")

    account1 = "Cash a/c"
    account2 = "Cash a/c"

    if "paid" or "issued" in verbs:
        if "paid" in verbs:
            account2 = nouns[0].title()+" a/c"
        else:
            account2 = proper_nouns[0].title()+" a/c"
        if check_cheques(nouns):
            return (account1.replace(account1, "Bank a/c"), account2)
        else:
            return (account1, account2)
main()