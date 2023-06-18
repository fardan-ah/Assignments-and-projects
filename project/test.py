import sys
import csv
import re
from tabulate import tabulate


with open("transactions.csv", "r") as file:
    reader = csv.reader(file)
    j = 0
    next(reader)
    for i in reader:
        j+=1
        date, transactions, amount = i
        journal = f"{transactions        Dr.  To {amount}"
        journal_entries = []
        journal_entries.append(journal)
print(tabulate(journal, headers=["Date", "Particulars", "Debit", "Credit"], tablefmt="rounded_outline"))