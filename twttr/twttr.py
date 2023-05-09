def main():
     text = shorten(input("Input: "))
     print(text)


def shorten(word):
    list = []
    shorten = " "
    for i in word:
        if (i.lower() or i.upper()) not in ["a", "e", "i", "o", "u"]:
                list += i
    return shorten.join(list).remove(" ")


if __name__ == "__main__":
     main()