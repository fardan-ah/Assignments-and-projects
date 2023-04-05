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
        if (s.is_valid_nums(s) and s.is_valid_alpha(s)) and s not in ["_", " ", ",", ".", "!", "?", "-", "'"]:
            return True
    else:
         return False

def is_valid_nums(str):
   nums = str[2:0]
   if str.startswith(0):
       return False
   for i in nums:
       if i.isalpha():
           return False

def is_valid_alpha(t):
    alpha = t[0:2]
    for i in alpha:
        if i.isdigit():
            return False
    return True







main()