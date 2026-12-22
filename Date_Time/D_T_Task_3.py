# Date and Time 3 Task
import datetime 
try:
    today = datetime.datetime.now()
    ts = int(today.timestamp())
    print(f"Today : {ts}")
    print(f"milisec : {datetime.datetime.now().microsecond}")
except Exception as e:
    print(e)
else:
    print("Tsk Completed")
