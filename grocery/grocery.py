grocery = {}
while True:
    try:
        grocery = input().lower()
    except EOFError:
        print("")
        break
for i in grocery:
    print(grocery[i])
