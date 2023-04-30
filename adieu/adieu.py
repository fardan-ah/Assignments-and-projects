import inflect

names = []
row = 0
ez = inflect.engine()

# Names list
while True:
    try:
        names.insert(row, input("Name: "))
        row += 1
    except EOFError:
        print("")
        break

max = len(names) - 1
print("Adieu, adieu, to ", end="")

if len(names) == 1:
    print(names[0])
elif len(names) == 2:
    for i in range(len(names)):
        if i == max:
            print("and", names[i])

        else:
            print(names[i], end="")
            print(", ", end="")
else:
    for i in range(len(names)):
        if i == max:
            print("and", names[i])

        else:
            print(names[i], end="")
            print(", ", end="")