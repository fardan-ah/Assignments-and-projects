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
        month, date, year = tmp.split("/")
        print(date, month, year)
        break
    except ValueError:
        month, year = tmp.split(",")
        month, date = month.split(" ")
        print(date, month, year)
        break
    except ValueError:
        pass

#for i in months:
   # if i