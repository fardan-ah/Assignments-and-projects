lengt = len(text)

def cw():
    text = input("Text: ")
    word = 1
    for i in range(lengt):
        if (text[i].isspace()):
            word += 1

    print(f"Words: {word}")
    return word
def count_letters(rtext):
    letter = 0
    length = len(text)
    for i in range(length):
        if (text[i].isalpha()):
            letter += 1
    return letter
main()