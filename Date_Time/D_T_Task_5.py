# Date and Time 5 Task
import calendar
try:
    year = int(input("Enter Year To cheak : "))
    month = int(input("Enter month To cheak : "))
    y ,m = calendar.monthrange(year,month)
    print(f"Total Days in year : {y} Total Days in month : {m}")
except Exception as e:
    print(e)
else:
    print("Task Completed")
