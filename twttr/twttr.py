import sys
def main():
     text = shorten(input("Input: "))
     print(*text, sep="")
     sys.exit(0)

def shorten(word):
    shorten = []
    for i in word:
        if (i.lower() or i.upper()) not in ["a", "e", "i", "o", "u"]:
                shorten += i
    return shorten


if __name__ == "__main__":
     main()