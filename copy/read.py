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
if len(names) == 3:
    names = ez.join(names[0], names[1], names[2])
print(names)