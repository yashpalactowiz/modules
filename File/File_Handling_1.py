# file Handling Task 1
try:
    fpath = "D:/22_12_Work.txt"
    with open(fpath, "r") as file: 
        n = int(input("Enter No : "))     
        for i in range(n):
            data = file.readline()
            print(data.strip()) 
        file.seek(0)  
            
except Exception as e:
    print(e)
else:
    print("Data read Successfully")
