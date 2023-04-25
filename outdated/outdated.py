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
    month, date, year = input().split("/")
    print(date, month, year)
except ValueError:
    month, year = 