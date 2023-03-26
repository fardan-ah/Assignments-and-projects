camel = input("camelCase: ")
print("snake_case: ", end="")
for letter in camel:
    if camel.islower():
        print(letter, end="")
    else:
        print(f"_{letter}", end="")
print()
