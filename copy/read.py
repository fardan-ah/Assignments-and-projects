lengt = len(text)
def main():
    text = input("Text: ")
    word = 1
    for i in range(lengt):
        if (text[i].isspace()):
            word += 1

    print(f"Words: {word}")
    return word

main()