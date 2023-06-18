camel = input("camelCase: ")
print("snake_case: ")
for letter in camel:
    if letter.islower():
        print(letter, end="")
    else:
        print(f"_{letter.lower()}", end="")
print()
