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

try:
    tmp = input()
    month, date, year = tmp.split("/")
    print(date, month, year)
except ValueError:
    month, year = tmp.split(",")
    month, date = month.split(" ")
    print(date, month, year)

#for i in months:
   # if i