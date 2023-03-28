text = input("Input: ").lower()
for i in text:
    if i not in ["a", "e", "i", "o", "u"]:
        print(i.upper(), end="")
print("")
