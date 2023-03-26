camel = input("camelCase: ")
for _ in range(len(camel)):
    if camel.islower():
        print(camel, end="")
    else:
        print(f"_{camel}", end="")
