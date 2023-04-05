def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    tmp = 0
    max = len(s)
    # begin with two letters, maximum characters are 6 and digits only in suffix (FIRST cant be 0)
    if 2 <= max <= 6:
        if (s[0] and s[1]).isalpha():
             s[max - 1].isdigit() and s[max - 2] != "0":
                    for i in s:
                        if s[i].isdigit():
                            if s[i] == 0:
                                return False
                        if i not in ["_", " ", ",", ".", "!", "?", "-", "'"]:
                            tmp += 1
                        else:
                            return False
                    if tmp == max:
                        return True
        else:
             return False
    else:
         return False

def is_valid_nums(str):
    max = len(str)
    for i in str:
        if i.isdigit() and i == 0:
            match i:
                case "2":
                    if (i + 3).isdigit() and (i + 2).isdigit() and (i + 1).isdigit():
                        return True
                case "3":
                    if (i + 2).isdigit() and (i + 1).isdigit():
                        return True
                case "4":
                    (i + 1).isdigit():
                        return True
                case "5":
                        return True
                case _:
                    return False
    return False

def is_valid_alpha(t):
    mid = len(s)/2
    alpha = t[0:mid]
    for i in alpha:
        if i.isalpha() and i == 0:
            






main()