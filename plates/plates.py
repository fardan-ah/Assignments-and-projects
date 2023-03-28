def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # begin with two letters
    if (i[0] and i[1]).isalpha():
        # MAx 6 characs
        if len(s) == 5:
            # NumbR only in suffix (FIRST cant be 0)
            if s[5].isdigit() and s[0] != 0:
                for i in s:
                    if i not in ["_", " ", ]






# No signs


main()