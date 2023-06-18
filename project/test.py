import sys
import csv

with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    j = 0
    for i in reader:
        j+=1
        date, transaction, amount = str(i).split(",")
        print(*date)
        print(*transaction)
        print(*amount)
        if j == 3:
            break