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
        if "/" in tmp:
            month, date, year = tmp.split("/")
            if date > 31:
                pass
            print(year, f"{int(month):02}", f"{int(date):02}", sep= "-")
        elif "," in tmp:
            month, year = tmp.split(",")
            month, date = month.split(" ")
            month = months.index(month)
            print(year, f"{int(month + 1):02}", f"{int(date):02}", sep= "-")
        break
    except ValueError:
        print()
        pass