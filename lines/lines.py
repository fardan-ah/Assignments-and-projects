import sys


def main():
    if check_commands() == True:
        sys.exit(0)
    with open(sys.argv[1], "r") as file:
        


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
