
from tabulate import tabulate

list = []
date = input("Name: ")
for i in  range(5):
    list.append([f"{date} Hello"])

print(tabulate(list, tablefmt="rounded_outline"))