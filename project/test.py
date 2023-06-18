import sys
import csv
import re

with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    j = 0
    for i in reader:
        j+=1
        date, transactions, amount = i.remove(').lstrip()
        print(type(date))
        if j == 3:
            break