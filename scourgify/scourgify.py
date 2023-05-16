import sys
import csv


def main():
    if check_commands() == False:
        sys.exit(1)
    tmp_list = []
    try:
        with open(sys.argv[1], "r") as file:
            reader = csv.DictReader(sys.argv[1])
            for row in reader:
                tmp_list.append({"name": row["name"], "house": row["house"]})
                print(tmp_list)

    except FileNotFoundError:
        print("Could not read invalid_file.csv")
        sys.exit(1)




def check_commands():
    # checks for the command line
    if len(sys.argv) == 1:
        print("Too few command-line arguments")
        return False
    elif len(sys.argv) > 2:
        print("Too many command-line arguments")
        return False

main()