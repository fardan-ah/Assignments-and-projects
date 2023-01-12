def main():
    text = input("Text: ")
    lengt = len(text)
    word = 1
    for i in range(lengt):
        if (text[i].isspace()):
            word += 1

    print(f"Words: {word}")
    return word
main()