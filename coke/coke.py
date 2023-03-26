amount = int(input("Insert coin: "))
due = 50
while True:
    if  0 < amount < due:
        due = due - amount
        print(f"Amount due: {due}")
        amount = int(input("Insert coin: "))
if due == 0:
    print("Change owed: 0")
