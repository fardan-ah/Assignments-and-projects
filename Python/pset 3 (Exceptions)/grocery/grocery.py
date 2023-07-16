# list(d) Return a list of all the keys used in the dictionary d.
# len(d) Return the number of items in the dictionary d.

grocery = {}

while True:
    try:
        item = input().upper()
    except EOFError:
        print()
        break
    # Iterate value for already existing item
    if item in grocery:
        grocery[item] += 1
    else:
        #item and value for new items
        grocery[item] = 1
for i in sorted(grocery):
    print(grocery[i], i, sep= " ")