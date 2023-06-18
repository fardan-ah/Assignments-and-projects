import sys
import csv
import re

with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    j = 0
    for i in reader:
        j+=1
        data = re.search(r"\b(\d{2}\-\d{2}\-\d{2})\,(\w+)\,(\d+)\b", str(i))
        date = data.group(1)
        transaction = data.group(2)
        amount = data.group(3)
        print(type(date))
        if j == 3:
            break