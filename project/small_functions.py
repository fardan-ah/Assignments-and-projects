# Checks for cheque payments
def check_cheques(n):
    if "cheque" in n:
        return True
    else:
        return False

# Checks the commands
def check_commands(argument):
    # Only one argument is required from the user
    if len(argument) != 2:
        print("Please provide one file at a time", len(argument))
        return False
    # Only csv file is accepted
    if not (argument[1].endswith(".csv")):
        print("Please provide a 'csv' file")
        return False