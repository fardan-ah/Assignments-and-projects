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
