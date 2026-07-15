"""a = 500
b= 458
mult =a/b
print(mult)
a , b , c = 3 , 5 ,9
TXT = "%"
print(3*TXT*5*9)
a , b = "4" , 5
TXT = "^"
print((a + TXT)*b)
a , b , c = 3 , 4 ,5
print(a*c+b)
a , b = 3 , 5
c = a/b
print(c)
a , b = 5.5 , 2
c= a//b
print(c , a//b)
a , b = 5 , -2
 c = a%b
 print(c)
name = input("name :")
age = int(input("age :"))
price= float(input("price:"))
print("my name is ",name ,"and i am ",age , "years old" , "my price is :" , price , "rupees"   )
light = input("light :")
if(light =="red"):
    print("stop")
elif(light =="yellow"):
    print("ready")
elif(light =="pink"):
    print("beautiful")
elif(light =="green"):
    print("go")
else:
    print("light is ghen pe taly")      

marks = input("marks :")

if(marks >= "90"):
    print("passed A")
elif(marks >= "80"):
    print("passed B")
elif(marks >= "70"):
    print("passed C")
elif(marks >= "60"):
    print("passed D")
else:
    print("fail")
age = int(input("age :"))
vote =("yes", "no" )[age<=18]                
print(vote)
num = 2
num **= 2
print(num)
a = 3
b = 5 
sum=(a+b)
print(sum)
first = int(input("enter first number :" ))
second = int(input("enter second number :" ))
print("sum :", first + second)
square = float(input("enter side :"))
print("area : " , square * square )
a = float(input("enter your first number :"))
b = float(input("enter your second number :"))
print("average" , (a + b /2))
str1 = "samad"
str2 = "muslim"
str_final = str1 + str2
print(str_final)
 
str1 = "chai"
str2 = "paratha "
str3 = "anda"
final_str = str1 + str2 + " " + str3
print(len(final_str))
str = "syedmuslimshah"
print(str[7])
str = "syed ghulam mustafa bukhari"
print(str[8 : ] , )
str = "superioruniversity"
print(str[-15:-2])
str = "i am your big fan superior university"
print(str.endswith("ity"))
str = "i studying in the superior university"
print(str.capitalize())
str = "i am studying python from erea college didi hello ohh heloo bache"
print(str.replace("e","a"), str.capitalize() , str.endswith("che"))
str = "i am alone in room"
print(str.replace("alone" , "with friends"))
str = "we are learning python and then machine learning"
print(str.find("machine"), str.find("g"))
str = " i am boss"
print(str.find("r"))
str = "leave me alone"
print(str.count("e"))
name = input("my name is :")
print(name , len(name))
age = int(input("my age is :"))
if(age >= 18):
    if(age >=80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("cannot drive")
number = int(input("the number is :")) 
if(number %2 == 0):
    print("even")
elif(number %2 == 1):
    print("odd")
else:
    print("none")
a = int(input("write the first number :"))
b = int(input("write the second number :"))
c = int(input("write the third number :"))
 
if(a>=b and a>=c ):
    print("first number is the largest:" , a)
elif(b>=c ):
    print("second number is the largest:" , b)
else:
    print("third number is the largest:" , c)
marks = [56.1 ,45 ,78 ,78.9]
print(marks)
print(len(marks))
print(marks[0])
print(type(marks))
data = ["chairs" , "fans" , "ac" , "camera"]
print(data[2])
data[2] = "projector"
print(data)
list = [ "a" , "c", "k" , "x" , "z" , "e" , "q"]
list.append("h")
print(list)
list = ["1", "4" ,"6" , "9"]
print(list.reverse())
print(list)
list = [ "r" , "y" , "x" , "c" ]
print(list.insert(-2 , "s"))
print(list)
list = [ "s" , "q" , "t" , "f"]
print(list.remove("t"))
print(list)
list= [ "1" , "4" , "6" , "9"]
print(list.pop(-4))
print(list)
#tuples
tup =(1 ,2 ,4 ,6 ,7 ,2 ,7,)
print(tup.index(7))
print(tup)
tup= (1,2,3,4,5,6,2,2,2,2,2,2,)
print(tup.count(2))
print(tup)
str1 = input("1st movie name is :")
str2 = input("2nd movie name is :")
str3 = input("3rd movie name is :")
list =[str1 , str2 , str3]
print(list)
list1= input["m" ,"a" , "k" , "a" , "m"]
list_copy=list1.copy()
list_copy.reverse()
if(list_copy == list1):
    print("palindrome")
else:
    print("non palindrome")
tup = ("A" , "C" , "B" , "A" , "A" , "G" , "A")
print(tup.count("A"))
print(tup)"""
 
#dictionaries and sets
"""data = {
    "key" : "value" ,
    "name" : "mudassir" ,
    "cgpa" : "3.76",
    "marks" : 67.78 ,
    "age" : 19 , 
    "semester" : "1st" ,
    "languages" : ["c" , "c++" , "java" , "c#"],
    "subjects" : ("phy" , "chem" , "maths"),
    "is_adult" : True
    }
null_data = {}
print(data["key"])
print(data["name"])
print(data["age"])
print(data["semester"])
print(data["languages"])
print(data["subjects"])
print(data["is_adult"])
data["name"] = "samad"
data["age"] = "34"
data["marks"] = "78"
data["university"] = "superior"
print(data)
print(null_data)
student = {
    "name" : "samad",
    "subject" : {
        "phy" : 45 ,
        "chem" : 76 ,
        "maths" : 56 ,
    }
}
print(student["subject"]["maths"])
student = {
    "name" : "samad",
    "subject" : {
        "phy" : 45 ,
        "chem" : 76 ,
        "maths" : 56 ,
    }
}
print((tuple(student.items())))
student = {
    "name" : "samad",
    "subject" : {
        "phy" : 45 ,
        "chem" : 76 ,
        "maths" : 56 ,
    }
}
print(student["name"])
print(student.get("name"))
student = {
    "name" : "samad",
    "subject" : {
        "phy" : 45 ,
        "chem" : 76 ,
        "maths" : 56 ,
    }
}
student.update({"city" : "mingora"})
print(student)
student = {
    "name" : "samad",
    "subject" : {
        "phy" : 45 ,
        "chem" : 76 ,
        "maths" : 56 ,
    }
}
new_dic = {"city" : "mingora" , "college" : "superior" }
student.update(new_dic)
print(student)
coll = {1,2,3,4}
print(coll)
print(type(coll))
coll = {1,2,3,4,"hello",8.78,2,2}
print(coll)
print(type(coll))
print(len(coll))
coll = set()
coll.add(1)
coll.add(2)
coll.add((1,2,3,"apnacollege"))
coll.add(8>=9 == "True")
coll.remove(2)
coll.clear()
print(len(coll))
coll = {"apna " , "colleg" , "swat"}
print(coll.pop())
print(coll.pop())
print(coll.pop()) #gives random values
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1.union(set2))
print(set1.intersection(set2))
#wap to save the following data
dic ={
    "table" : ["a piece of furniture"  , "list of facts and figures "],
    "table" : ("a piece of furniture"  , "list of facts and figures "),
   "cat" : "a small animal"
}
print(dic)
#2nd program
subjects = {
    "muslim" , "samad" , "emaan" , "mudassir" , "samad" , "emaan"
}
print(subjects)
print(len(subjects))
#3rd program
marks = {}
x = int(input("enter phy :"))
marks.update({"phy" : x})
x = int(input("enter chem :"))
marks.update({"chem" : x})
x = int(input("enter math :"))
marks.update({"math" : x})
print(marks)
#4rth program
set = {9}
set.add("9.0")
print(set)"""
#loops chapter 5 
#infinite values
"""while True:
    print("hello")
i = 1
while i <=5:
    print("aleem")
    i += 1
i = 1
while i <=100:
    print(i)
    i += 1
i = 100
while i >=1:
    print(i)
    i -= 1    
print("loop ended")    
n = int(input("enter the number :"))
j = 1
while j <= 10 :
   print(n*j)
   j += 1

n = [1 ,4 , 9 ,16 , 25 , 36 , 45]
idx = 0
while idx < len(n):
    print(n[idx])
    idx += 1

nums = (1,4,9,16,25,36,45)

x = 9

i = 0
while i < len(nums):
    if(nums[i] == x):
        print("FOUND AT index : " , i)
    i += 1

i = 0
while i <= 5:
    if(i == 3):
        i += 1
        break
    print(i)
    i += 1


i = 0
while i <= 5:
    if(i == 3):
        i += 1
        continue
    print(i)
    i += 1

i = 1
while i <= 10:
    if(i%2 == 0):
        i += 1
        continue
    print(i)
    i += 1

i = 0
while i <= 10:
    if(i%2 != 0):
        i += 1
        continue
    print(i)
    i += 1
#for loop
list ="apnaaacollege"

for val in list:
  if(val == "e"):
    print("e found")
    continue
  print(val)
else:
  print("end")


list ="apnaaacollege"

for val in list:
  if(val == "e"):
    print("e found")
    break
  print(val)
else:
  print("end")
#1st practice
list = (1,4,9,16,25,36,49,64,81,100)
x = 1

idx = 0
for val in list:
    if(val == x):
        print("number is found at idx" , idx)
    idx += 1
#num =range(10)

#for i in num :
    #print(i)

for i in range(10):
    print(i)
for i in range(1 , 10):
    print(i)
for i in range(1 , 20 , 3):
    print(i)
#for i in range(1 , 101):
    #print(i)
for i in range(100 , 0 , -1):
    print(i)
    
n = int(input("enter number :"))

for i in range(1, 11):
    print(n * i)
for i in range(10):
    pass

    print("xyz")

n = 6

sum = 0
for i in range(1, n+1):
    sum += i  
    print("total sum is :" , sum)


n = 8
fact = 1

for i in range(1, n+1):
    fact *= i

print("factorail is :" , fact)

#chapter #6 function & recursion

def cal_diff(a , b):
    return(a - b)

diff = cal_diff(34556, 23678)
print(diff)

def cal_num(a,b,c):
    sum = a+b+c
    average = sum/3
    print(average)
    return(average)

val = cal_num(24,56,86)
#default parameters 
def cal_num(a,b,c=7):
    sum = a+b+c
    average = sum/3
    print(average)
    return(average)

val = cal_num(3,5)

cities = ["lahore", "islamabad","multan"]
def print_len(list):
    print(len(list))

print_len(cities)


cities = ["lahore", "islamabad","multan"]
print(cities[0] , cities[1] , cities[2] )
print(type(cities))

cities = ["lahore", "islamabad","multan"]   
def print_list(list):
    for items in list:
        print(items, end = " ")

print_list(cities) 


def cal_fact(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    print(fact)
cal_fact(8)

def exchanger(usd_val):
    pkr_val = usd_val * 290
    print(usd_val , "usd =" , pkr_val , "pkr")
exchanger(3956)

#recursion
def wakhaya(n):
    if(n == 0):
        return 
    print(n)
    wakhaya(n-1)
wakhaya(11)

def fact(n):
    if(n==1 or n==0):
        return 1
    return fact(n-1) * n

print(fact(2))

def cal_sum(n):
    if(n==0):
        return 0
    return cal_sum(n-1) + n
sum = cal_sum(17)
print(sum)


#chapter #8 OOPS
#class and objects
class talibelam():
    name = "mudassir"
    name2 = "muslim"

t1 = talibelam()
print(t1.name)

t2 = talibelam()
print(t2.name2)




class student():
    def __init__(self , name , marks):
        self.name = name
        self.marks = marks 
        print("adding new students")
s1 = student("muslim" , 54)
print(s1.name , s1.marks)

s2 = student("mudassir" , 23)
print(s2.name , s2.marks)


class shop():
    def __init__(self , name , address):
        self.name = name
        self.address = address
        print("the information about the shop :")

S1 = shop("phrmacy store" , "manglor")
print(S1.name , S1.address)

S2 = shop("badree super store" , "charbagh")
print(S2.name , S2.address)


class student():
    def __init__(self , name , marks):
        self.name = name
        self.marks = marks
    def hello(self):
        print("subject info" , self.name)

    def get_marks(self):
        return self.marks
    
    
    

s1 = student("maths" , 78 )
s1.hello()
print(s1.get_marks())

s2 = student("phy" , 45 )
s2.hello()
print(s2.get_marks())

s3 = student("bio" , 67)
s3.hello()
print(s3.get_marks())

@staticmethod
class help_me():
    print("abc")
help_me()


#abstraction
class Car:
    def __init__(self):
       self.acc = False
       self.brk =False
       self.clutch = False 
     
    def start(self):
       self.acc =True
       self.clutch = True
       print("car started")
    
Car1 = Car()
Car1.start()

#payment method
class account():
    def __init__(self , bal , acc):
        self.balance = bal
        self.account_no = acc
    def debit(self , amount):
        self.balance -= amount
        print("Rs." , amount , "was debited")
        print("total balance =" , self.get_balance())
    def credit(self , amount):
        self.balance += amount
        print("Rs." , amount , "was credited")
        print("total balance =" , self.get_balance())
    def get_balance(self):
        return self.balance 
acc1 = account(100000 , 123)
acc1.debit(1890)
acc1.credit(1890)
acc1.debit(99000)
acc1.credit(50000)

#print(acc1.balance , acc1.account_no) 
#print(acc1.account_no)

#extra for traffic police not working this code
class traffic_police():
    def __init__(self , challan_give , skip_people ):
        self.challan_give = challan_give
        self.skip_people = skip_people

    def check(self , amount):
        self.challan_give += amount
        print("Rs." , amount , "is total")
        print("total challan" , self.get_breakrules())
    def skip(self , amount):
        self.skip_people -= amount
        print("Rs." , amount , "is remaining")
        print("total challan" , self.get_breakrules())
    def get_breakrules(self):
        return self.challan_give
    
police1 = traffic_police(1000 , 10)
police1.skip(23)
police1.check(234)
police1.skip(10)
police1.check(100)

#rough work
class products():
    def __init__(self , product_name ,  quality):
        self.product_name = product_name
        self.quality = quality
    def add_to_cart(self , pamper , good):
        self.product_name += pamper
        self.quality += good
        print("this product is added" )
        print("total products" , self.ready_cart)
    def remove_from_cart(self, soap , bad):
        self.product_name -= soap
        self.quality -= bad
        print("this is remove ")
        print("total product" , self.ready_cart)
    def ready_cart(self):
        return self.ready_cart
products1 = products(100 , 13)
products1.add_to_cart("dal")
products1.remove_from_cart("cahwal")


#chapter #9 part 2 OOPS
#del keyword
class students():
    def __init__(self , student):
        self.student = student

s1 = students("mudassir")
print(s1.student)
del s1.student
print(s1.student)


#private like in __acc_num they become private
class account():
    def __init__(self , acc_num , acc_pass):
        self.acc_num = acc_num
        self.__acc_pass = acc_pass
acc1 = account(1234 , "abcd")
print(acc1.acc_num)
print(acc1.__acc_pass)


#accessing this password because we access ir from inside the class (internally)
class account():
    def __init__(self , acc_num , acc_pass):
        self.acc_num = acc_num
        self.__acc_pass = acc_pass

    def reset_pass(self):
        print(self.__acc_pass)
acc1 = account(1234 , "abcd")
print(acc1.acc_num)
print(acc1.reset_pass())

#inheritence 
#single line 
class car():
    color = "black"
    @staticmethod
    def start():
        print("car is started")
    @staticmethod
    def stop():
        print("car is stoped")
class Toyotacar(car):
    def __init__(self , name):
        self.name = name

car1 = Toyotacar("fortuner")
car2 = Toyotacar("prius")

print(car1.start())
print(car1.stop())
print(car1.color)

#multiline
class car():
    @staticmethod
    def start():
        print("car is started")
    @staticmethod
    def stop():
        print("car is stoped")
class Toyotacar(car):
    def __init__(self , brand):
        self.brand = brand
class prius(Toyotacar):
    def __init__(self, type):
        self.type = type
car1 = prius("electric")
car1.start()

#multiple
class A():
    varA = "welcome to class A"
class B():
    varB = "welcome to class B"
class C(A , B):
    varC = "welcome to class C"
c1 = C()
print(c1.varC)
print(c1.varB)
print(c1.varA)


#this is basically super() type in inheritence
class car():
    def __init__(self , type , benz):
        self.type = type
        self.benz = benz
        @staticmethod
        def start():
            print("car is started")
        @staticmethod
        def stop():
            print("car is stopped")
class toyotacar(car):
    def __init__(self, name , type , benz):
        self.name = name
        super().__init__(type , benz)
car1 = toyotacar("prius" , "electric" , "g")
print(car1.type)
print(car1.benz)

#class method
class person():
    name = "mudassir"
    def changename(self , name):
        self.name = name

p1 = person()
p1.changename("syed mudassir zaib")
print(person.name)
print(p1.name)
 
class person():
    name = "mudassir"
    def changename(self , name):
        self.__class__.name = "syed mudassir zaib storay" #we can use this
        person.name = "manglor swat"  #or this

p1 = person()
p1.changename("syed mudassir zaib")
print(person.name)
print(p1.name)

#  @class method
class person():
    name = "mudassir"
    @classmethod
    def changename( cls , name):
      cls.name = name 
p1 = person()
p1.changename("syed mudassir zaib")
print(person.name)
print(p1.name)

#property --- like if the teacher give marks of phy and its wrong so they wanna change like we use property 
class student:
    def __init__(self , phy , chem , math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property
    def percentage(self):
            return str((self.phy + self.chem + self.math) / 3 ) + "%"

stu1 = student(98 , 97 , 96)
print(stu1.percentage)

stu1.phy = 86
print(stu1.percentage) 

#polymorphism 
#using like simple
class complex:
    def __init__(self , real , img):
        self.real = real
        self.img = img

    def shownumber(self):
        print(self.real , "i +" , self.img , "j")

    def add(self , num2):
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex(newreal , newimg)
    

num1 = complex(1 , 5)
num1.shownumber()

num2 = complex(3 , 6)
num2.shownumber()
print("--------")
num3 = num1.add(num2)
num3.shownumber()

#dunder function like __sub__
class complex:
    def __init__(self , real , img):
        self.real = real
        self.img = img

    def shownumber(self):
        print(self.real , "i +" , self.img , "j")
    
    def __add__(self , num2):
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex(newreal , newimg)



    def __sub__(self , num2):
        newreal = self.real - num2.real
        newimg = self.img - num2.img
        return complex(newreal , newimg)
    

num1 = complex(7 , 9)
num1.shownumber()

num2 = complex(3 , 6)
num2.shownumber()
print("--------")
num3 = num1 - num2
num3.shownumber()

print("--------")
num3 = num1 + num2
num3.shownumber()


#practice exercise for finding the perimter & area of a circle
class circle():
    def __init__(self , rad):
        self.rad = rad

    def Area(self):
       return  3.14 * self.rad**2 #or use 22/7
    
    def perimeter(self):
        return 2 * 3.14 * self.rad #or use 22/7

c1 = circle(14)
print("area of a cirle " ,c1.Area())
print("perimeter of a circle" ,c1.perimeter())
#another example:
class order():
    def __init__(self , item , price):
        self.item = item
        self.price = price

    def __gt__(self , ord2):
         return self.price > ord2.price

ord1 = order("chips" , 20)
ord2 = order("tea" , 15)

print(ord1 > ord2)
#rough work program
class library_book():
    def __init__(self, name , bookno ):
        self.name = name
        self.bookno = bookno


b1 = library_book("atomic" , 13)
print(b1.bookno)
print(b1.name)

#small mini project of guessing random number
import random

target = random.randint(1, 100)

while True:
    userchoice = input("Guess the Target or Quit(Q) :")
    if(userchoice == "Q"):
        break
    userchoice = int(userchoice)
    if(userchoice == target):
        print("Success : correct Guess..")
        break
    elif(userchoice < target):
        print("your number was too small.Take a bigger guess...")
    else:
        print("your number was too big.Take a small guess...")


print(" ----Game over----")

#random password generator
import random
import string


pass_len = 10
char_values = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
    password += random.choice(char_values)

print("Your password is: " , password)"""

x = "hello world" 
y = "i am learning python" 
print(x+y)
print(x , y)
print(x)
print(y)


















   
    

