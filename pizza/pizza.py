from tabulate import tabulate
import sys
import csv


def main():
    if check_commands() == False:
        sys.exit(1)
    try:
        menu = []
        with open(sys.argv[1], "r") as file:
            # reader = csv.reader(file)
            food, small, large = sys.argv[1].split(",")
            menu.append[food, small, large]
            print(tabulate[menu])
    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)


def check_commands():
    # checks for the command lines
    if len(sys.argv) == 1:
        print("Too few command-line arguments")
        return False
    elif len(sys.argv) > 2:
        print("Too many command-line arguments")
        return False
    elif not (sys.argv[1].endswith(".csv")):
        print("Not a Python file")
        return False

main()