"""#conditions
#if and elif and else condition
a = int(input("number 1 is:"))
b = int(input("number 2 is :"))
if a >= b:
    print("True")
elif a <= b:
    print("false")
else:
    print("Non")

#checking positive and negative number 
number1 = -1
number2 = 0
if number1 > 0:
	print("positive ")
elif number1 < 0:
	print("Negative")
      
#checking of age 18
age = 20
if age >= 18:
      print("you are adult")
      print("you can vote")
      print("you can apply for CNIC")

#we can use also variables
is_login_in = True
if is_login_in:
      print("Welcome Back!")

#checking grades 
score = int(input("Number :"))

if score >= 90:
  print("Grade: A")
elif score >= 80:
  print("Grade: B")
elif score >= 70:
  print("Grade: C")
elif score >= 60:
  print("Grade: D")
else:
    print("Grade: Z")

#checking age group
age = int(input("Age is:"))

if age == 18:
  print("you are eligible for CNIC")
elif age < 18:
  print("you are under 18+")
elif age > 18:
  print("Adult")


#checking days
day = int(input("Day :"))

if day == 1:
  print("Monday")
elif day == 2:
  print("Tuesday")
elif day == 3:
  print("Wednesday")
elif day == 4:
  print("Thursday")
elif day == 5:
  print("Friday")
elif day == 6:
  print("Saturday")
elif day == 7:
  print("Sunday")
else:
  print("Non-day , Their is only 7 days in week")


#checking odd and even number
number = int(input("Number is :"))
if number % 2 ==0:
  print("Even")
else:
  print("Odd")

#Temperature checking
Temperature = float(input("Temperature is :"))

if Temperature > 30:
  print("its Hot")
elif Temperature > 20:
  print("its Warm")
elif Temperature > 10:
  print("its cool")
else:
  print("its cold")

#using of if & else condition
username = input("Name is :")

if len(username) > 2:
  print(f"Welocme : {username}")
else:
  print(f"No-welocme {username}")


#shorthand condition

a = 5
b = 2
if a > b : print("a is greater than b")

#shorthand condition
a = int(input("number:"))
print("Even") if a % 2 == 0 else print("odd")

#grade 
marks =int(input("Marks :"))
grade = print("A") if marks > 80 else "B" if marks > 70 else "C" if marks > 60 else "D"
print(grade)

#finding bigger value through shorthand condition
a = int(input("A ="))
b = int(input("B ="))
bigger_value = a if a > b else b
print(f"Bigger is : {bigger_value}")

#finding greater value
a = int(input("A :"))
b = int(input("B :"))

print("A") if a > b else print("=") if a == b else print("B")

#finding greater value
A = 122
B = 100
max_val = A if A > B else B
print(f"Max Value : {max_val}")

#shorthand if and else conditions
username = ""
display_name = username if username else "Guest"
print("Welcome! " ,display_name)

username = "Mudassir"
display_name = username if username else "Guest"
print("Welcome!" , display_name)

#operators And Gate
a , b , c = 12,10,100
if a>b and c > a :
    print("both are true")
  
a , b , c = 12,10,100
print("both are true") if a > b and c > a else None

#OR Gate
a , b , c = 12,10,100
if a>b or c < a :
    print("Atleast one is true")

a , b , c = 12,10,100
print("Atleast one is true") if a > b or c > a else None


#Not gate 
a , b = 12,100
print("a is not greater than b") if not a > b else None


#And,Or Not
age = int(input("age is :"))
is_student = False #false means person is not a student (false also means 0)
is_discount = True #True means person has discount (True also means 1)
if (age < 18 or age > 65 ) and not is_student or is_discount:
    print("Discount Applies")
  
#doing example of login page
username = "Mudassir"
password = 12345
is_verified = True

if (username and password and is_verified):
    print("login Successful")
else:
    print("Login failed ")

#score valid and invalid in conditions and also in Gates  
score = int(input("Score is :"))

if(score >= 0 and score <= 100):
    print("valid score")
else:
    print("Invalid score")

#nested if 
x = int(input("X :"))
if x > 10:
    print("Above 10")
    if x > 20:
        print("Above 20")
        if x == 10:
            print("Exactly 10")
    else:
      print("Other ")


#nested if in checking driving license
age = 19
has_license = False

if age >= 18:
  if has_license:
    print("You can drive")
  else:
    print("You need a license")
else:
  print("You are too young to drive")


#nested if in checking exam (score,attendence and assignments)
score = int(input("X :"))
attendence = int(input("Y :"))
assignment_submission = False

if score >= 60:
  if attendence >= 80:
    if assignment_submission:
      print("pass with A grade")
    else:
      print("pass without assignment")
  else:
    print("pass but with low attendence")
else:
  print("Fail")


#temperature
temperature = int(input("X :"))
is_sunny = False

if temperature >= 20:
  if is_sunny:
    print("Good weather for beach")
  else:
    print("Good weather but not good for beach")
else:
  print("Cold")

#using 2nd method in AND gate
temperature = 25
is_sunny = True
humidity = 34

if temperature > 20 and is_sunny or humidity > 30:
  print("Perfect beach weather!")

#
username = "mudassir"
password = 0
is_active = True

if username:
    if password:
        if is_active:
            print("login successful")
        else:
            print("Not active")
    else:
        print("Password required")
else:
    print("username required")

#grade calculation with nested logic
score = int(input("score is :"))
is_credit = int(input("is_credit is :"))

if score > 70:
    if is_credit > 1:
        print("A+ grade")
    else:
        print("A grade")
elif score > 60:
    print("B grade")
else:
    print("C or below garde ")


#pass statement in conditions
a , b = 12 , 200
if b > a:
    pass 

#without pass statement wills how error
a , b = 12 , 200
if b > a:

#placeholder for future implementation
age = 19

if age < 18:
  pass  # TODO: Add underage logic later
else:
  print("Access granted")

score = 85
if score > 80:
    pass
    #this is excellent
#this will show error indentation
print("Score processed")


#using pass statement in different branches(checking the number is -tive or +tive)
value = int(input("X :"))
if value < 0:
    print("negative")
elif value == 0:
    pass
else:
    print("positive ")

#Mini project
age = int(input("Enter your age: "))
marks = float(input("Enter your percentage: "))
test_pass = input("Did you pass entry test? (yes/no): ").lower() == "yes"
income = int(input("Enter family income: "))
hostel = input("Do you need hostel? (yes/no): ").lower() == "yes"

base_fee = 100000
final_fee = base_fee
scholarship = False

if age >= 17:
    if marks >= 60:
        if test_pass:
            admission = True

            if marks >= 80:
                if income <= 50000:
                    scholarship = True
                    final_fee = base_fee * 0.5

            if hostel:
                final_fee = final_fee + 30000

        else:
            admission = False
            reason = "Entry test failed"
    else:
        admission = False
        reason = "Marks too low"
else:
    admission = False
    reason = "Under age"

print("\nResult")

if admission:
    print("Admission confirmed")

    if scholarship:
        print("Scholarship granted")
    else:
        print("No scholarship")

    print("Final fee:", int(final_fee))
else:
    print("Admission rejected")
    print("Reason:", reason)"""


#random password generator
import random
import string


pass_len = 10
char_values = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
    password += random.choice(char_values)

print("Your password is: " , password)
