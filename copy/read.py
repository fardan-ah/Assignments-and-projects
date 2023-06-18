
from tabulate import tabulate

list = []

for i in  range(3):
    date = input("Name: ")
    transaction = input("Name: ")
    amount = input("Name: ")

    list.append([date, transaction, amount])

print(tabulate(list,header=["Date", "Transaction", "Amount"], tablefmt="rounded_outline"))