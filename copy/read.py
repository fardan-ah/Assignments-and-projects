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

if len(names) == 1:

elif len(names) == 