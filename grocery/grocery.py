# list(d) Return a list of all the keys used in the dictionary d.
# len(d) Return the number of items in the dictionary d.

def main():
    i = 0
    #grocery = {
    #    input().lower()
    #}
    while True:
        try:
             grocery = {
                input().lower()
            }
            #grocery[] = dict.get(input().lower())
        except EOFError:
            print("")
            break

    print(grocery)
main()