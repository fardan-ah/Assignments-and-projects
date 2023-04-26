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
            if int(date) > 31 or int(month) > 12 or (month in months):
                pass
            else:
                print(year, f"{int(month):02}", f"{int(date):02}", sep= "-")
                break
        elif "," in tmp:
            month, year = tmp.split(",")
            month, date = month.split(" ")
            month = months.index(month)
            if int(date) > 31 or int(month) > 12 or (date in months):
                pass
            else:
                print(year, f"{int(month) + 1:02}", f"{int(date):02}", sep= "-")
                break
        else:
            pass
    except (NameError, ValueError):
        pass
