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
        if (is_valid_nums(s) and is_valid_alpha(s)) and s not in ["_", " ", ",", ".", "!", "?", "-", "'"]:
            return True
    else:
         return False


# Begin with two letters
def is_valid_alpha(t):
    alpha = t[0:2]
    for i in alpha:
        if i.isdigit():
            return False
    return True


# Digits only in suffix (First can't be 0)
def is_valid_nums(str):
   max = len(str)
   nums = str[2:max]
   if nums.startswith("0"):
       return False
   else:
       for i in nums:
           if i.isalpha():
               return False
           elif i == len(nums):
               return True


main()