from sys import argv
from small_functions import check_commands

if check_commands(argv):
    print("Yes")
else:
    print("No")