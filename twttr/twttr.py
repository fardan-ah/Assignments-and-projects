text = input("Input: ")
for i in text:
    if i not in ["a", "e", "i", "o", "u"]:
        print(i.reverse(), end="")
print("")
