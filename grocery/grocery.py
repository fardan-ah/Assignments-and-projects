grocery = {}
while True:
    try:
        grocery = input().lower()
    except EOFError:
        print("")
        break
for i in range(len(grocery)):
    print(grocery[i])
