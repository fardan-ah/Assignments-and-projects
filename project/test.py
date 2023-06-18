import sys
import csv

with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    for i in reader in range(3):
        date, transaction, amount = str(i).split(",")
        print(date, transaction, amount)