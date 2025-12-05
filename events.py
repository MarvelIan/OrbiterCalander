import datetime


x = datetime.datetime.now()
print(x)
print(x.year)
print(x.month)
print(x.day)
print(x.strftime("%A"))

time = x.strftime(":%H:%M")

while True:
    date_input = input("Enter a date (YYYY-MM-DD): ")
    try:
        user_date = datetime.datetime.strptime(date_input, "%Y-%m-%d")
        print("You entered:", user_date.strftime("%A, %B %d, %Y"))

    except ValueError:
        print("Invalid date format. Please try again.")
while True:


