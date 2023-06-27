from tabulate import tabulate

def create_table(data):
    headers = ["Date", "Transaction", "Debit", "Credit"]
    table = tabulate(data, headers=headers, tablefmt="fancy_grid")
    print(table)

def main():
    data = []

    while True:
        date = input("Enter the date (or 'done' to finish): ")
        if date.lower() == "done":
            break

        transaction = input("Enter the transaction (press enter for each item, type 'done' when finished): ")
        transaction_list = []

        while transaction.lower() != "done":
            transaction_list.append(transaction)
            transaction = input("Enter the next item: ")

        debit = float(input("Enter the debit amount: "))
        credit = float(input("Enter the credit amount: "))

        data.append([date, "\n".join(transaction_list), debit, credit])

    create_table(data)

if __name__ == "__main__":
    main()
