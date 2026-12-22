# Date and Time 2 Task
import datetime 
try:
    today = datetime.datetime.today()
    yesterday =  today - datetime.timedelta(days=1)
    tommrow =  today + datetime.timedelta(days=1)
    print(f"Today : {today.date()}")
    print(f"yesterday : {yesterday.date()}")
    print(f"tommrow : {tommrow.date()}")
except Exception as e:
    print(e)
else:
    print("Tsk Completed")
