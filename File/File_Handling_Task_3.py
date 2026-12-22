# file Handling Task 3
fdata=["1","hello","yashpal","22.70"]
try:
    fpath = "D:/sample.txt"
    with open(fpath, "w") as file:
        for i in fdata:
            file.write(i+"\n")     
except Exception as e:
    print(e)
else:
    print("Data Write Successfully")
