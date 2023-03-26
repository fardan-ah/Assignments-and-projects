camel = input("camelCase: ")
print("snake_case: ", end="")
for _ in range(len(camel)):
    if camel.islower():
        print(camel, end="")
    else:
        print(f"_{camel}", end="")
print()
