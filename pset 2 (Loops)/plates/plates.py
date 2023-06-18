def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    tmp = 0
    max = len(s)
    if 2 <= max <= 6:
        if is_valid_nums(s) and is_valid_alpha(s):
            for i in s:
                if i not in ["_", " ", ",", ".", "!", "?", "-", "'"]:
                    tmp += 1
            if tmp == max:
                return True
    else:
        return False


# Begin with two letters
def is_valid_alpha(t):
    alpha = t[0:3]
    tmp = 0
    for i in alpha:
        tmp += 1
        if tmp == 3 and i.isdigit():
            return True
        if i.isdigit():
            return False

    return True


# Digits only in suffix (First can't be 0)
def is_valid_nums(str):
    mid = int(len(str) / 2)
    nums = str[mid : len(str)]
    max = len(nums)
    tmp = 0
    if nums.startswith("0"):
        return False
    else:
        for i in nums:
            tmp += 1
            if tmp == max and i.isalpha():
                return False
            else:
                return True


if __name__ == "__main__":
    main()
