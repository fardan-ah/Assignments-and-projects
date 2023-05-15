import sys
def main():
    if check_commands() == True:
        sys.exit(1)
    elif check_commands() == False:
        sys.exit(0)


def check_commands():
    #checks for the command lines
    if len(sys.argv()) == 1:
        print("Too few command-line arguments")
        return False
    elif len(sys.argv()) > 2:
        print("Too many command-line arguments")
        return False
    elif len(sys.argv()) == 2 and sys.argv().endswith(".py"):
        return True

main()