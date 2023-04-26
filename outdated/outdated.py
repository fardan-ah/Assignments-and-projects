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
        tmp = input("Date: ").strip()
        if int(date) <= 31 and int(month) <= 12:
            if "/" in tmp:
                month, date, year = tmp.split("/")
            elif "," in tmp:
                month, year = tmp.split(",")
                month, date = month.split(" ")
                month = months.index(month)
        else:
             pass
    except NameError:
        print()
        pass
    else:
        break
print(year, f"{int(month):02}", f"{int(date):02}", sep= "-")