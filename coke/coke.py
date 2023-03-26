amount = int(input("Insert coin: "))
while True:
    if amount < 50:
        print(f"Amount due: {amount - 50}")
    elif amount == 50:
        print("Change owed: 0")
        break