import sys
import csv
import re

with open("transactions.csv", "r") as file:
    reader = csv.DictReader(file)
    j = 0
    for i in reader:
        j+=1
        data = re.search(r"(\d+\-\d+\-\d+)\,(\w+)\,(\d+)", str(i))
        date = data.groups(1)
        transaction = data.group(2)
        amount = data.group(3)
        print(type(date))
        if j == 3:
            break