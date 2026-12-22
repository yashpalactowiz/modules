# file Handling Task 2
fdata=[]
try:
    fpath = "D:/22_12_Work.txt"
    with open(fpath, "r") as file: 
        n = int(input("Enter No : "))     
        for i in range(n):
            data = file.readline()
            print(data.strip()) 
            fdata.append(data.strip())
        file.seek(0)  
    print(fdata)       
except Exception as e:
    print(e)
else:
    print("Data read Successfully")
