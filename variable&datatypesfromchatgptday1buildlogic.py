"""#Day 1 tasks
print("Student info")
name = "Syed mudassir zaib"
age = 20
program = "BS-Ai"
percentage = 84.23
print(name)
print(age)
print(program)
print(percentage)





#task 2
age = input("age is :")
age1= int(age)
print("After 5 years i will be " ,age1 + 5)


#task 3
age = 25
cgpa = 3.14
role = "Ai engineer"
bool = True
print(type(age),type(cgpa),type(role),type(bool))





#Day 2 tasks 1
#calculator
x = int(input("Enter 1st number :"))
y = int(input("Enter 2nd number :"))
print("Addition of x and y is :" , x + y)
print("subtraction of X and y is :", x - y)
print("multiplication of X and y is :", x * y)
#print("Division of X and y is :", x / y)
print("power of x to y is :",x**y)
#print("modulus of x and y is :",x%y)

if y != 0:
    print("division",x/y)
else:
    print("not divided by 0")


#task 2
#even or odd number
user = int(input("Enter your number :"))
if user %2==0:
    print(user," is Even")
else:
    print(user," is Odd")

x = int(input("1st number :"))
y = int(input("2nd number :"))
z = int(input("3rd number :"))
sum = x + y + z
product = x * y * z
average = (x + y + z) // 3
print("Sum of numbers is : ",sum)
if sum %2 == 0:
    print(sum," is Even")
else:
    print(sum," is Odd")
print("prduct of numbers is :",product)
print("average of number is :" ,average)
if average > 10:
    print("average is :",average," and is greater than 10")
else:
    print("average is :",average, " and is samller tha 10")
if product/sum:
    print("Product is divisible by sum")
else:
    print("Product is not divisible by sum")




#challenge mood in day 2
#mood score
morning = int(input("give mood_score from 0-10 for morning :"))
evening = int(input("give mood_score from 0-10 for evening :"))
night = int(input("give mood_score from 0-10 for night :"))
average = (morning + evening + night)/3
if morning == 0 or evening == 0 or night == 0:
    print("i think your todays is so bad")
if average >= 8:
    print("Youre in a great mood today")
elif average >= 5:
    print("Youre feeling okay")
elif average <5:
    print("Cheer up today might be tough ")
print("youre average mood_score is :" , average)


#day 3 
#conditional statements
#task 1 age division in three categories
age = int(input("age is :"))
if age < 13:
    print("child")
#elif age >= 13 and age <= 19:
elif 13 <= age <= 19:
    print("Teen")
else:
    print("Adult") 


#task 2
num = int(input("number is :"))
if num > 0:
    print("+tive number")
elif num < 0:
    print("-tive number")
else:
    print("zero")


#task 3
user_name = "mudassir"
pass_word = "12345678@zaib"
username = input("username is :")
password = input("Enter your Password :")
if username ==user_name and password == pass_word:
    print("login successful")
else:
    print("invalid")

#task #
num1 = int(input("num 1 is :"))
num2 = int(input("num 2 is :"))
if num1 > num2:
    print(num1,"is greater")
elif num1 == num2:
    print("same")
else:
    print(num2,"is greater")

#task 1
x = int(input("X is :"))
if x > 10:
    print("X is greater than 10")
else:
    print("Less than 10")


#task 2
x = int(input("Age is :"))
if x >= 18:
    print("You can vote")
    print("you can drive")
else:
    print("U are under age")


balance = int(input("balance is :"))
if balance >= 500:
    print("U can transact")
else:
    print("insufficeint balance")

#for loop 
for i in range(11):
    if i == 0:
        continue
    print(i)


for i in range(0,21,2):
    print(i)

for i in range(1,6):
    print(i)


for i in range(1,11):
    print(i)

for i in range(1,21):
   if i % 2 == 0:
      print(i)

i = 5
while i >= 1:
    print(i)
    i = i - 1
else:
print("Blast off")


for i in range(1,51):
    if i%3==0 and i%5==0:
        print("fizzbuzz")
    elif i%3==0:
        print("fizz")
    elif i%5==0:
        print("buzz")
    else:
        print(i)

for i in range(1,21):
    if i %2 ==0:
        print(i,"Even")
    else:
        print(i,"Odd")

sum = 0
for i in range(1,11):
    sum += i
print(sum)


fruits = ["apple", "banana", "mango"]
for i,fruit in enumerate(fruits):
    print(i,fruit)

for i in range(6):
    print(i)
else:
    print("Loop ended")

for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()


for i in range(4):
    for j in range(5):
        print("Hello")

for i in range(3):
    for j in range(2):
        print("*", end=" ")
    print()


for i in range(1, 4):
    for j in range(2):
        print(i, end=" ")
    print()

for i in range(2):
    for j in range(3):
        print(i, j)

for i in range(1,4):
    for j in range(i):
        print(i,end=" ")
    print()

for i in range(1,4):
    for j in range(i):
        print(j,end=" ")
    print()


for i in range(3):
    for j in range(i):
        print("X")

for i in range(1, 5):
    for j in range(i):
        print("*", end=" ")
    print()

for i in range(1, 4):
    for j in range(i):
        print(j, end=" ")
    print()

for i in range(2, 5):
    for j in range(i):
        print(i, end=" ")
    print()

for i in range(2, 5):
    for j in range(i):
        print(j, end=" ")
    print()

for i in range(4, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


for i in range(1, 4):
    for j in range(i):
        print(j, end=" ")
    print()

for i in range(1,4):
    for j in range(i):
        print(i,end=" ")
    print()



for i in range(1,5):
    for j in range(i):
        print(j,end=" ")
    print()

for i in range(1,5):
    for j in range(i):
        print("*",end=" ")
    print()


for i in range(4,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()


for i in range(1,5):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

for i in range(1,4):
    for j in range(i):
        print(i)


for i in range(3):
    for j in range(i+1):
        print("*", end=" ")
    print()  # moves to next row


for i in range(4):
    for j in range(i):
        print("*",end=" ")
    print()"""

