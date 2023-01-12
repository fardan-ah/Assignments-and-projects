def main():
    text = input("Text: ")
    length = len(text)
    count = 0
    for i in range(lenght):
        if (text[i].isalpha()):
            count+=1
    print("Letter: "+ count)
main()