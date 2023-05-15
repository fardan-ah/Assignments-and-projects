import sys
def main():
    if check_commands() == True:
        print("Hello")
        sys.exit(0)
    elif check_commands() == False:
        print("HI")
        sys.exit(1)


def check_commands():
    #checks for the command lines
    if len(sys.argv) == 1:
        print("Too few command-line arguments")
        return False
    elif len(sys.argv) > 2:
        print("Too many command-line arguments")
        return False
    elif len(sys.argv) == 2 and sys.argv[1].endswith(".py"):
        return True

main()