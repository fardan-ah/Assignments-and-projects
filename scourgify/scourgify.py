import sys
import csv


def main():
    if check_commands() == False:
        sys.exit(1)

    tmp_list = []
    try:
        with open(sys.argv[1], "r") as file:
            reader = csv.DictReader(file)
            # Append correct form of names in the tmp list
            for row in reader:
                last, first = row["name"].split(",")
                tmp_list.append({"first": first, "last": last, row["house"]})

        # Make new file
    with open(sys.argv[2], "w") as n_file:
            writer = csv.DictWriter(n_file, fieldnames=["first", "last", "house"])
                    tmp_dict = {
                        "first" and "last": first.lstrip() + "," + " " + last,
                        "house": row["house"]
                    }
                    # Print headers
                    if tmp == 1:
                        writer.writeheader()
                        tmp += 1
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
