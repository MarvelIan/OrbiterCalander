import datetime
x = datetime.datetime.now()
print(x)
print(x.year)
print(x.month)
print(x.day)
print(x.strftime("%A"))

y = datetime.datetime(2020, 5, 17)
print(y)
print(y.strftime("%B %d, %Y"))

