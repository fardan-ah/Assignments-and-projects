# list(d) Return a list of all the keys used in the dictionary d.
# len(d) Return the number of items in the dictionary d.

def main():
    i = 0
    grocery = {}
    while True:
        try:
           grocery = grocery.get(input().lower())
        except EOFError:
            print("")
            break
    for i in grocery:
        print(i)
main()