names = []
row = 0

# Names list
while True:
    try:
        names.insert(row, input("Name: "))
    except EOFError:
        break
