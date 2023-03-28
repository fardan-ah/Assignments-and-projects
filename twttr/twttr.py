text = input("Input: ")
for i in text:
    if i not in ["a", "e", "i", "o", "u"].casefold():
        print(i, end="")
print("")
