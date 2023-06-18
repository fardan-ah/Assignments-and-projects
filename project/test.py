import sys
import csv
import re

with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    j = 0
    header = next(reader)
    for i in reader:
        j+=1
        date, transactions, amount = i
        print(date, transactions, amount)
        if j == 3:
            break