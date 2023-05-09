def main():
    greet = input("Greeting: ").lower().strip()
    print(value(greet))


def value(greeting):
    if "hello" in greeting:
        return "$0"
    elif "h" in greeting[0]:
        return "$20"
    else:
        return "$100"


if __name__ == "__main__":
    main()
