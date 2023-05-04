from random import randint
def main():
    x, y = getint()
    print(x, y)

def getint():
    return randint(9, 10), randint(3, 4)

main()