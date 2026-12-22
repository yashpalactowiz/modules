# file Handling Task 5
try:
    fpath = "D:/22_12_Work.txt"
    with open(fpath, "r") as file: 
        data = file.readline()
        fline = data.strip('\n')
        print(fline[1:])
except Exception as e:
    print(e)
else:
    print("Data read Successfully")




