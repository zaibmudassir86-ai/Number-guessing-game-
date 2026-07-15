"""f = open("demp.txt" , "r")
data = f.read(10)
print(data)
print(type(data))
f.close()
f = open("demp.txt" , "r")
data = f.readline()
data1 = f.readline()
print(data)
print(data)
f = open("demp.txt" , "w")
data = f.write("i am learning python from zero")

f.close()



f = open("demp.txt" , "a")
data = f.write(" /ni am learning python from zero 1234")

f.close()



f = open("demp.txt" , "r+")
data = f.write("xyz")

f.close()

import os
os.remove("extra.txt")

with open ("extra.txt" , "w") as f:
    f.write("hi everyone\n we are learning file i/o \n using java. ")
    f.write("i like programing")

with open ("extra.txt" , "r") as f:
    data = f.read()

new_data = data.replace("java" , "python")
print(new_data)    

word = "learning"
with open ("demp.txt" , "r") as f:
    data = f.read()
    if(data.find(word) != -1):
        print("found")
    else:
        print("not found")




def check_for_line():
    word = "python"
    data = True
    line_no = 1
    with open ("demp.txt" , "r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
                return
            line_no += 1
    return -1

print(check_for_line())"""


count = 0
with open ("demp.txt" , "r") as f:
    data = f.read()

    nums = data.split(",")
    for val in nums:
        if(int(val)% 2 == 0):
         count += 1
print(count)





    
