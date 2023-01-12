def main():
    text = input("Text: ")
    lengt = len(text)
    count = 0
    for i in range(lengt):
        if (text[i].isalpha()):
            count+=1
    print(f"Letter: {count}")
main()