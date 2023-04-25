# list(d) Return a list of all the keys used in the dictionary d.
# len(d) Return the number of items in the dictionary d.

def main():
    grocery = {}
    for i in grocery:
        try:
            i["items"] = input().lower()
        except EOFError:
            print("")
            break
    for i in grocery:
        print(i)
main()