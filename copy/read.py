
from tabulate import tabulate

list = []

for i in  range(3):
    date, amount, transaction= input(": ").split(",")


    list.append([date, transaction, amount])

