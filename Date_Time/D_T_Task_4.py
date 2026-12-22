# Date and Time 4 Task
import datetime 
try:
    today = datetime.datetime.now()
    print(today)
    dm = datetime.datetime.today().replace(microsecond=0)
    print(dm)
except Exception as e:
    print(e)
else:
    print("Tsk Completed")
