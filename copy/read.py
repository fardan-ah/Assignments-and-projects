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
max = len(names) - 1
print("Adieu, Adieu, to ", end="")
if len(names) == 1:
    print(names)
else:
    for i in names:
        if i == (len(names) - 1):
            print("and", i)

        else:
            print(i, end="")
            print(", ", end="")
