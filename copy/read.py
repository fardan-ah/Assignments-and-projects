names = []
i = 0
while True:
    if i < 4:
        names[i] = input("name: ")
        i += 1
    else:
        break
for j in names:
    print(names[j])