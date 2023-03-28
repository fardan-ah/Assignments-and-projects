text = input("Input: ")
for i in text.lower():
    if i not in ["a", "e", "i", "o", "u"]:
        if text.isupper() or i.isupper():
            print(i.upper(), end="")
        else:
            print(i, end="")
print("")
