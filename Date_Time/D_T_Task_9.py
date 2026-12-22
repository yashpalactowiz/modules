import datetime
s = []

y = int(input("Enter Year : "))
fday = datetime.date(y, 1, 1)
for month in range(1, 13):
    st1 = (5 - fday.weekday()) % 7
    st2 = 1 + st1 + 7
    ss = datetime.date(y, month, st2)
    s.append(ss)
for d in s:
    print(d.strftime("%Y-%m-%d (%B %d)"))

