amount = int(input("Insert coin: "))
due = 50
while True:
    if 0 < amount < 50:
        due = due - amount
        print(f"Amount due: {due}")
        amount = int(input("Insert coin: "))
print("Change owed: 0")
