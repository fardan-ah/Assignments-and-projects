grocery = {}
while True:
    try:
        grocery = input().lower()
    except EOFError:
        print("")
        break
