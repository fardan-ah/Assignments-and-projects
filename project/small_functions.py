import sys
import time

# Print like typewriter
def typewriter_print(text, delay=0.09):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

# Checks for cheque payments
def check_cheques(n):
    if "cheque" in n:
        return True
    else:
        return False

# Checks the commands
def check_commands(argument):
    # Only one argument is required from the user
    if len(argument) != 1:
        print("\033[1mInputError: Please provide one file at a time \033[0m\n")
        return False
    # Only csv file is accepted
    if not (argument[0].endswith(".csv")):
        print("\033[1mInputError: Please provide a 'csv' file\033[0m\n")
        return False