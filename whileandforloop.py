"""#while loop in python
i = 0
while i < 11:
    print(i)
    i += 1

#break statement
i = 0
while i < 11:
    print(i)
    if i == 10:
        break
    i += 1

#continue statement
i = 0
while i < 11:
    i += 1
    if i == 10:
        continue
    print(i)

#else statement 
i = 0
while i < 11:
    print(i)
    i += 1
else:
    print("i is no longer than 10")
    

#Mini project of ATM Machine
Balance = 5000
running = True

print("1. Check balance")
print("2. withdraw money")
print("3. deposit momey")
print("4. Exit")

choice = input("Enter your choice :")
if choice == "1":
    print("your balance is : " , Balance)
elif choice == "2":
    amount = int(input("Enter amount to withdraw : "))
    if amount <= Balance:
        print("withdraw successful ")
    else:
        print("insufficient balance")
elif choice == "3":
    amount = int(input("Enter amount to deposit :"))
    print("Deposit successful")
elif choice == "4":
    print("Thank you for using ATM")
    running = False
else:
    print("invalid choice")



#Mini-project of passwordchecker
password = "mudassir12345"
attempts = 0
while attempts < 3:
    user_password = input("Your password is :")
    if user_password == password:
        print("Password correct")
        break
    else:
        print("invalid password")
    attempts += 1
if attempts == 3:
    print("Too many attempts , Account locked")


#Now for loop 
#in list
list = ["apple" , "banana" , "mango" ]
for x in list:
    print(x)

#in string
for x in "banana":
    print(x)

#for loop using break statement
list = ["apple" ,"rose" , "banana" , "mango" ]
for x in list:
    print(x)
    if x == "banana":
        break

list = ["apple" ,"rose" , "banana" , "mango" ]
for x in list:
    if x == "banana":
        break
    print(x)


#for loop using continue statement

list = ["apple" ,"rose" , "banana" , "mango" ]
for x in list:
    if x == "banana":
        continue
    print(x)

#Range is for loop
for x in range(6):
    print(x)

for x in range(1,11):
    print(x)

for x in range(0,31,3):
    print(x)

#adding else statement in for loop
for x in range(0,31,3):
    print(x)
else:
    print("Table of 3 is finally finished")


#break statement will not run if you write your code by break statement
for x in range(6):
    if x == 3:
        break
    print(x)
else:
    print("this block will not be executed")

#nested loop
adj = ["red" , "big" , "tasty"]
fruits = ["apple " , "strawbeery" , "cherry"]

for x in adj:
    for y in fruits:
        print(x,y)
    

#pass statement
for x in [1,2,3]:
    pass 


fast_food = ["Burger" , "Shawarma" , "Pizza"]
drinks = ["water" , "pepsi" , "juice"]

for x in fast_food:
    for y in drinks:
        print(x,y)
#MINI project using for loop for hospital managemnet system
print("Hospital Patient checkup System")
how_many_patients_today = int(input("How many patients have come to hospital today :"))
normal_patients_count = 0
serious_patients_count = 0
critical_patients_count = 0
for p in range(1,how_many_patients_today + 1):
    print("\npatient" , p)

    name = input("Patient name is:")
    temperature = float(input("Temperature is :"))

if temperature <= 37:
    print(name , "Noraml condition")
    normal_patients_count += 1
elif temperature <= 39:
    print(name , "serious condition")
    serious_patients_count += 1
else:
    print(name , "critical condition")
    critical_patients_count += 1

print("\nDaily Hospital Report")
print("Total patients" , how_many_patients_today)
print("normal patient " ,normal_patients_count)
print("serious patient" , serious_patients_count)
print("critical patient" , critical_patients_count)"""

def fibonacci():
    a,b = 0,1
    while True:
        yield a
        a,b = b, a+b
gen = fibonacci()
for _ in range(100):
    print(next(gen))