from tabulate import tabulate

def create_table(data):
    headers = ["Date", "Particulars", "Debit", "Credit"]
    table = tabulate(data, headers=headers, tablefmt="fancy_grid")
    print(table)

def main():
    data = []

    while True:
        date = input("Enter the date (or 'done' to finish): ")
        if date.lower() == "done":
            break

        debit = input("Enter the debit account: ")
        credit = input("Enter the credit account: ")
        amount = float(input("Enter the amount: "))

        data.append([date, f"{debit}    Dr", amount, ""])
        data.append(["", f"    To {credit}", "", amount])
        data.append(["", "─────────────────────────────────────", "", ""])

    create_table(data)

if __name__ == "__main__":
    main()
