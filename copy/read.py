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
for i in names:
    if len(names) == 3:
        names = ez.join(i, i+1, i+2)
print(names)