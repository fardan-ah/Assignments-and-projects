from tabulate import tabulate
credit = "elect acc"
debit = "personal acc"

journal = f"{debit}        Dr.  To {credit}"
print(tabulate(journal, headers=["Date", "Particulars", "Debit", "Credit"], tablefmt="rounded_outline"))