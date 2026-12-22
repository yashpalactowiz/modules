from datetime import datetime

try:
    d1 = input("Enter Date (DD/MM/YYYY): ")
    d2 = input("Enter Date (DD/MM/YYYY): ")
    
    date1 = datetime.strptime(d1, "%d/%m/%Y")
    date2 = datetime.strptime(d2, "%d/%m/%Y")

    # Subtract the date objects directly
    days = abs((date1 - date2).days)
    print(days)
except Exception as e:
    print(e)
else:
    print("Task Completed")
