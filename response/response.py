from validator_collection import validators

def main():
    print(response(input("What's your email address? ")))


def response(email):
    if validators.email(email):
        return "Valid"

    else:
        return "Invalid"


if __name__ == "__main__":
    main()