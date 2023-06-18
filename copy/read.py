
from tabulate import tabulate

list = []
name = input("Name: ")
for i in  range(5):
    list.append([f"{name}, Hello"])

print(tabulate(list, tablefmt="rounded_outline"))