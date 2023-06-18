
from tabulate import tabulate

list = []

for i in  range(3):
    date, amount, transaction= input(": ").split(",")


    list.append([date, transaction, amount])

print(tabulate(list,headers=["Date", "Transaction", "Amount"], tablefmt="rounded_outline"))