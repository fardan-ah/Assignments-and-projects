camel = input("camelCase: ")
for letter in camel:
    if letter.islower():
        print(letter, end="")
    else:
        print(f"_{letter}", end="")
print()
