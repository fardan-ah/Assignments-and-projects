def main():
     text = shorten(input("Input: "))


def shorten(word):
    for i in word:
        if (i.lower() or i.upper()) not in ["a", "e", "i", "o", "u"]:
                shorten = shorten + i
                print(i, end="")
    print("")


if __name__ == "__main__":
     main()