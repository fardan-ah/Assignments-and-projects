import sys


def main():
    if check_commands() == False:
        sys.exit(0)
    line_count = 0
    with open(sys.argv[1], "r") as file:
        for i in file:
            i = i.lstrip()
            if i.startswith(" ") or i.startswith("#"):
                pass
            else:
                line_count += 1

    print(line_count)


def check_commands():
    # checks for the command lines
    if len(sys.argv) == 1:
        print("Too few command-line arguments")
        return False
    elif len(sys.argv) > 2:
        print("Too many command-line arguments")
        return False
    elif len(sys.argv) == 2 and sys.argv[1].endswith(".py"):
        return True
    else:
        print("Not a Python file")


main()
