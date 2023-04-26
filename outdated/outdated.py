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
        if "/" in tmp:
            month, date, year = tmp.split("/")
            print(year, f"{int(month):02}", f"{int(date):02}", sep= "-")
        elif "," in tmp:
            month, year = tmp.split(",")
            month, date = month.split(" ").title()
            month = months.index(month)
            print(year, f"{int(month):02}", f"{int(date):02}", sep= "-")
        break
    except ValueError:
        print()
        pass

#for i in months:
   # if i