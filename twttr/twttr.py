text = input("Input: ")
for i in text.lower():
    if i not in ["a", "e", "i", "o", "u"]:
        print(i, end="")
print("")
