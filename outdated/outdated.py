months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True:
    try:
        tmp = input()
        if "-" in tmp:
            month, date, year = tmp.split("/")
            print(date, month, year)
        elif "," in tmp:
            month, year = tmp.split(",")
            month, date = month.split(" ")
            print(year, f"{month:-02}", f"{date:-02}", sep= "-")
            print(f"{n:02}")
        break
    except ValueError():
        print()
        pass

#for i in months:
   # if i