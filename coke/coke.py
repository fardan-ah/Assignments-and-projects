amount = int(input("Insert coin: "))
due = 50
while True:
    if amount != due:
        due = due - amount
        print(f"Amount due: {due}")
        amount = int(input("Insert coin: "))
    elif due == 0:
        print("Change owed: 0")
        break
