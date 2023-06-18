from tabulate import tabulate
n = 0
journal_entries = []
while True:
    n += 1
    debit, credit = input(":").split(",")
    journal = debit, "          Dr To", credit
    journal_entries.append(journal)
    if n == 3:
        break
print(tabulate(journal_entries, headers=["Date", "Particulars", "Debit", "Credit"], tablefmt="rounded_outline"))

