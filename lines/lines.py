import sys


#checks for the command lines
if sys.argv() == 1:
    print("Too few command-line arguments")
elif sys.argv() > 2:
    print("Too many command-line arguments")
else:
    print("")