tmp = input("What is the Answer to the Great queation of Life, the Universe and Everything? ").casefold().strip()
if tmp == "42" or tmp == "forty-two" or tmp == "forty two":
    print("Yes")
else:
    print("No")