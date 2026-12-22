# file Handling Task 3
try:
    fpath = "D:/Task5.txt"
    with open(fpath, "w") as file:
         for i in range(26):
                lt = chr(65+i)
                file.write(lt+"\n") 
except Exception as e:
    print(e)
else:
    print("Data Write Successfully")
