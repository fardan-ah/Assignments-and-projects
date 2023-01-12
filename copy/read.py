def main():
    text = input("Text: ")
    lengt = len(text)
    letters = 0
    for i in range(lengt):
        if text[i].isalpha():
            letters += 1
    print(f"Letter: {letters}")
main()