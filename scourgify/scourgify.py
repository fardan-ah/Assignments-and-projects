import sys
import csv


def main():
    if check_commands() == False:
        sys.exit(1)

    tmp = 1
    try:
        with open(sys.argv[1], "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                last, first = row["name"].split(",")
                with open(sys.argv[2], "w") as file:
                    writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
                    tmp_dict = {
                        "first": first.lstrip() ,
                        "last": last,
                        "house": row["house"]
                    }
                    
                    # Print headers
                    if tmp == 1:
                        writer.writeheader()
                        tmp -= 1
                    writer.writerow(tmp_dict)

        sys.exit(0)

    except FileNotFoundError:
        print("Could not read invalid_file.csv")
        sys.exit(1)


def check_commands():
    # checks for the command line
    if len(sys.argv) < 3:
        print("Too few command-line arguments")
        return False
    elif len(sys.argv) > 3:
        print("Too many command-line arguments")
        return False


main()
