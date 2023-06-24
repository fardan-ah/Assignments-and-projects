# Checks for cheque payments
def check_cheques(n):
    if "cheque" in n:
        return True
    else:
        return False

# Checks the commands
def check_commands():
    # Only one argument is required from the user
    if len(argv) != 2:
        print("Usage: Python_file file.csv")
        return False
    # Only csv file is accepted
    if not (argv[1].endswith(".csv")):
        print("Program accepts only a csv file")
        return False