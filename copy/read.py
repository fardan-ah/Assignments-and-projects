
from tabulate import tabulate

list = []
date = input("Name: ")
transaction = input("Name: ")
amount = input("Name: ")
for i in  range(5):

    list.append([date, transaction, amount])

print(tabulate(list,header=[] tablefmt="rounded_outline"))