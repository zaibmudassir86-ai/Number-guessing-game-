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



#Random password generator
import random
import string


pass_len = 10
char_values = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
    password += random.choice(char_values)

print("Your password is: " , password)