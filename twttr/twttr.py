def twttr():
    text = input("Input: ")
    for i in text:
        if (i.lower() or i.upper()) not in ["a", "e", "i", "o", "u"]:
                print(i, end="")
    print("")
