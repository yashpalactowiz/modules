# Date and Time 6 Task
date_list=[]
import datetime 
try:
    today = datetime.datetime.today()
    print(today.date())
    for d in range(1,13):
        today =  today + datetime.timedelta(days=20)
        print(today.date())
except Exception as e:
    print(e)
else:
    print("Tsk Completed")
