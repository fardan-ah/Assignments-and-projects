from tabulate import tabulate, SEPARATING_LINE
n = 0
journal_entries = []
amount = 23000
date = 12-12-2003
while True:
    n += 1
    debit, credit = input(":").split(",")
    journal = date, debit and SEPARATING_LINE and credit, amount, amount
    journal_entries.append(journal)
    if n == 1:
        break
print(tabulate(journal_entries, headers=["Date", "Particulars", "Debit", "Credit"], tablefmt="rounded_outline",))

