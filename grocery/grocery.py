grocery = {}
for item in grocery:
    try:
        grocery[item] = input().lower()
    except EOFError:
        print("")
        break
for i in range(len(grocery)):
    print(grocery[i])
