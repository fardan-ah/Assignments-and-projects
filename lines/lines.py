import sys

def check_commands():
    #checks for the command lines
    if sys.argv() == 1:
        print("Too few command-line arguments")
        return False
    elif sys.argv() > 2:
        print("Too many command-line arguments")
        return False
    elif sys.argv() == 2 and sys.argv():
        return True