due = 50
while True:
    print(f"Amount Due: {due}")
    amount = int(input("Insert Coin: "))
    if amount in [25, 10, 5]:
        due = due - amount
    if due <= 0:
        print(f"Change Owed: {-due}")
        break
