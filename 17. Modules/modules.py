from math import factorial
print(factorial(5))
print(factorial(100))

from math import sin, pi, sqrt
print(sin(pi/4))
print(1/sqrt(2))

l = ["a","b","c","d"]
from random import choice
print(choice(l))

import datetime

today = datetime.date.today()
print(today)

time = datetime.datetime.now()
print(time)

year = datetime.datetime.now().year
print(year)

mont = datetime.datetime.now().month
print(mont)

day = datetime.datetime.now().day
print(day)


import calendar
for i in range(1,13):
    print(calendar.month(2026,i))



