grocery = {}
item = 0
qtity = 0
while True:
    item += 1
    try:
        grocery[item] = input().lower()
    except EOFError:
        print("")
        break
for i in grocery[item]:
    print(grocery[item])
