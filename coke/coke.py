amount = int(input("Insert coin: "))
while True:
    if amount < 50:
        amount = 50 - amount
        print(f"Amount due: {amount}")
        amount = int(input("Insert coin: "))
print("Change owed: 0")
