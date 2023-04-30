import inflect

names = []
row = 0
ez = inflect.engine()

# Names list
while True:
    try:
        names.insert(row, input("Name: "))
    except EOFError:
        break
names = ez.join(f"{names[0]}", f"{names[1]}", f"{names[2]}")
print(names)