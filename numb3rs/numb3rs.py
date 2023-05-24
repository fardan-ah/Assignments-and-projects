import re
import sys


def main():
    if validate(input("IPv4 Address: ")) == True:
        print("True")
    else:
        print("False")



def validate(ip):

    # Ip address should follow the format (#.#.#.#)
    matches = re.search(r"^([0-9]+)\.([0-9]+)\.([0-9]+)\.([0-9]+)$", ip)

    # Return false if user does not follow the format
    if not matches:
        return False

    # Loop through the group to verify the condition (# <= 255)
    for i in range(4):
        if int(matches.group(i+1)) > 255:
            print("False")
            raise(SystemExit)

    return True


if __name__ == "__main__":
    main()