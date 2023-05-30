from validator_collection import validators

def main():
    print(response(input("What's your email address? ")))


def response(e):
    try:
        # e passed as an argument in email function
        validators.email(e)

    # Email function from validators return Value error if it is not valid
    except ValueError:
        return "Invalid"

    # Absence of Value error means the email is valid
    else:
        return "Valid"


if __name__ == "__main__":
    main()