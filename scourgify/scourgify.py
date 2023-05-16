import sys
import csv


def main():
    if check_commands() == False:
        sys.exit(1)
    




def check_commands():
    # checks for the command line
    if len(sys.argv) == 1:
        print("Too few command-line arguments")
        return False
    elif len(sys.argv) > 2:
        print("Too many command-line arguments")
        return False