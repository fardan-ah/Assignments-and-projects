# list(d) Return a list of all the keys used in the dictionary d.
# len(d) Return the number of items in the dictionary d.

grocery = {}

while True:
    try:
        item = input().lower()
    except EOFError:
        print()
        break
    if item in grocery:
        grocery[item] += 1
    else:
        #item and value
        item = 1
for i in grocery:
    print(grocery[i])

    list = {
        number : 123, digits : 90
    }
    for i in list:
        print(i)