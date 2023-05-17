import sys
import csv


def main():
    if check_commands() == False:
        sys.exit(1)

    tmp_list = []
    try:
        with open(sys.argv[1], "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                last, first = row["name"].split(",")
                tmp_dict = {"first": first, "last": last, "house": row["house"]}
                tmp_list.append(tmp_dict)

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