def main():
    while True:
        try:
            grocery = {
                "items" : input().lower()
            }
        except EOFError:
            print("")
            break
    for i in grocery:
        print(i["items"])
main()