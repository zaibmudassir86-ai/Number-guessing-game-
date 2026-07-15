"""#finding healthy and unhealthy food in list
foods = ["fburger" , "fpasta" , "fpizza" , "papple", "pmango" , "porange", "elephant"]
new_list =["unhealthy" if x.startswith("f")   else "healthy"  for x in foods ]
print(new_list)

#printing value above from my range my range is 500
expenses = [200 , 434 , 560 , 2300, 499 , 1000]
newlist = [ x for x in expenses if x > 500 ]
print("my new list budget above from my limit is :" , newlist)

#making the names for same format
names = ["ahmad" , "aslam" , "rashid" , "akbar"]
newlisr = [x.upper()  for x in names]
print("My proffesional names of my all fellows is : " , newlisr)"""

age = int(input("age is :"))
marks = float(input("marks is :"))
entry_test = input("did you passed the test? (yes/no)").lower() == "yes"
family_income = int(input("family income is :"))
hostel_need = input("did u need hostel? (yes/no)").lower() == "yes"

base_fee = 10000
final_fee = base_fee
scholarship = False 
if age >= 17:
    if marks >= 60:
        if entry_test:
            admission = True
    if marks >= 80:
        if family_income < 50000:
            final_fee = base_fee * 0.5
            scholarship = True
        if hostel_need:
            final_fee = base_fee + 30000
        else:
            admission = False
            reason = "Entry test failed"
    else:
        admission = False
        reason = "low marks"
else:
    admission = False
    reason = "lower age"
print("\nresult")

if admission:
    print("admission confiremed")
    if scholarship:
        print("scholarship granted")
    else:
        print("no scholarship")
        print("final fee:" , int(final_fee))
else:
    print("admission rejected")
    print("reason " , reason)




            


