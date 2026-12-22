# Date and Time 1 Task

try:
    year = int(input("Enter Year To cheak : "))
    if((year%400==0 or year%4==0 )and year%100!=0):
        print(f"{year} Is Leap Year")
    else:
        print(f"{year} Is Not A Leap Year")
except Exception as e:
    print(e)
else:
    print("Tsk Completed")
