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
        if (s[0] and s[1]).isalpha() and max <= 6 and s[max - 1].isdigit() and s[max - 2] != "0":
                    for i in s:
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

def is_Walid(s):
     alphas = []
     digits = []
     for i in s.isalpha():
          alphas = i
     for j in s.isdigit():
          digits = j
     max = len(s)
     if 2 <= max <= 6:
          if alpha[0] and alpha[1]




main()