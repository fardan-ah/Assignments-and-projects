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
        elif "," in tmp:
            month, year = tmp.split(",")
            month, date = month.split(" ")
            month = months.index(month)
    except ValueError:
        print()
        pass
    else:
         if int(date) > 31:
                pass
         elif int(month) > 12:
              pass
         else:
              break
print(year, f"{int(month) + 1:02}", f"{int(date):02}", sep= "-")