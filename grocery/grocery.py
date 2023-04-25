def main():
    row = 0
    while True:
        try:
            grocery = {
                row['items'] : input().lower()
            }
            row += 1
        except EOFError:
            print("")
            break
    for i in grocery:
        print(i["items"])
main()