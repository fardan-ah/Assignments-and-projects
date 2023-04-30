import inflect

names = []
row = 0
ez = inflict.engine()

# Names list
while True:
    try:
        names.insert(row, input("Name: "))
    except EOFError:
        break
names = ez.join(names[0], names[1], names[2])