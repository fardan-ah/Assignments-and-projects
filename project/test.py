import sys
import csv
import re

with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    j = 0
    for i in reader:
        j+=1
        data = re.search(r"\d")
        print(type(date))
        if j == 3:
            break