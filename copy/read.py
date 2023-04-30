names = []
i = 0
while True:
    if i < 2:
        names = input("name: ")
        i += 1
    else:
        break
for j in names:
    print(j)