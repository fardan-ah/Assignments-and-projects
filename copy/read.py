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
print("Adieu, Adieu, to", end="")
if len(names) == 1:
    print(names)
else:
    for i in names:
        if i != len(names):
            print(i, end="")
        else:
            print("and", i)
