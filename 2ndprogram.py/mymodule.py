"""#writing a function and then calling it in a module
def greeting(name):
    print("Hello",name)
import mymodule
mymodule.greeting("Mudassir")

#same as dictionary and calling it in a module
person1 ={
    "name" : "Mudassir",
    "age" : 20 ,
    "country" : "Pakistan"
}
import mymodule
a = mymodule.person1["age"]
print(a)

#we can also import our module by another name 
import mymodule as mx
b = mx.person1["country"]
print(b)

#import platform and it will saying about our current system like window
import platform
c = platform.system()
print(c)

#dir() function is used that list all function and variable names in a module
import platform
d = dir(platform)
print(d)

#we can also import from our module 
from mymodule import person1
print(person1["name"])

#A small project about checking our time
#CURRENT TIME
import time 
i = 1
while True:
    current_time=time.strftime("%H:%M:%S")
    print("Current time is :" , current_time)
    i += 1
    break

import random
characters="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
password=""
for i in range(8):
    password += random.choice(characters)
print("your password is :" , password)


#small mini project
import time 
import random
def password_gen():
    characters="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    password = ""
    for i in range(8):
        password+=random.choice(characters)
        return password
print("signup page")
username = input("enter you name:")
password=password_gen()
sign_up_time=time.strftime("%H:%M:%S")
print("your genertaed password is" , password)
print("Account created at:", sign_up_time)
print("\nlogin page")
user_pass = input("enter your pass:")
if user_pass == password:
    login_time=time.strftime("%H:%M:%S")
    print("login successful")
    print("login time :" , login_time)
else:
    print("wrong password")


#DATETIME

import datetime
x = datetime.datetime.now()
print(x)

#here %A hame current day show karta hai
import datetime
x = datetime.datetime.now()
print(x.year)
print(x.strftime("%A"))


import datetime
x = datetime.datetime(2026,2,7)
print(x)


#%B here bhi show karta hai current month
import datetime
x = datetime.datetime(2018, 6, 1)
print(x.strftime("%B"))


import datetime
x = datetime.datetime.now()
print(x.year)
print(x.strftime("%I"))


#small project about that will show us our current date,day,time if its weekend say enjoy and if not then do work
import datetime

now = datetime.datetime.now()
date = now.strftime("%d %B %Y")
day = now.strftime("%A")
time = now.strftime("%I:%M %p")

print("Today info")
print("Date:" , date)
print("Day:" , day)
print("Time:" , time)

if day == "Saturday" or day == "Sunday":
    print("Enjoy your weekend")
else:
    print("Nope beta its working days")



#MATH MIN() AND MAX()
x = min(21,32,43)
y = max(32,21,43)
print(x)
print(y)

#ABSOLUTE VALUE
x = abs(-7.221)
print(x)


#POWER VALUE
X = pow(4,3)
print(X)

#import math module(build-in module)
import math
x = math.sqrt(81)
print(x)

#import math module and using ceil and floor function
import math
x = math.ceil(3.1)
y = math.floor(3.1)
print(x)
print(y)


import math 
z = math.pi
y = math.factorial(5)
print(z)

#mini project complex calculator using math and random module of finding sqrt(),power(),factorail(),random number
import math 
import random

print("Complex calculator")
print("1. square root ")
print("2. power ")
print("3. Factorial")
print("4. Random number")

user_choice = int(input("Enter number from 1-4 :"))
if user_choice == 1:
    num = float(input("Enter number :"))
    print("Square root of number is :", math.sqrt(num))
elif user_choice == 2:
    x = int(input("number is :"))
    y = int(input("number is :"))
    print("power of y to x:" , math.pow(x,y))
elif user_choice == 3:
    z = int(input("factorial of :"))
    print("Factorial of number is :" , math.factorial(z))
elif user_choice == 4:
    print("Random number is :", random.randint(1,100))
else:
    print("Invalid number")

#JSON  
#loads will load data from json to python 
import json
x = '{"name" : "mudassir" , "rollnum" : 232 , "section" : 1}' #Data in json   
y = json.loads(x) #parse means yaw ze kawal to y to x
print(y["name"])  # data will be in python 
print(y["rollnum"])
print(y["section"])


#now data from python to json using dumps
import json
x = { 
    "name" : "mudassir" , 
    "class" : "Bs-Ai" ,
    "section" : 1 ,
    "height" : True 
}

y = json.dumps(x)
print(y)


#we can convert only some like its given below
import json

print(json.dumps({"name": "John", "age": 30})) #dic
print(json.dumps(["apple", "bananas"]))  #list
print(json.dumps(("apple", "bananas")))  #tuple
print(json.dumps("hello"))  #string
print(json.dumps(42))   #int
print(json.dumps(31.76))  #float
print(json.dumps(True))  #Bool True
print(json.dumps(False)) #Bool False
print(json.dumps(None))  #none


#now data in python and converting it into json 
import json 
x = {
    "name" : "mudassir" ,
    "age" : 20 ,
    "married" : False ,
    "divorced" : True ,
    "children" : ("usman" , "fatima") ,
    "cars" : [
        {"model" : "BMW" , "color" : "white"} ,
        {"model" : "mercz" , "color": "black"}
    ]
}

y = json.dumps(x)
print(y)

#we can also use indent method to make some space and make it easier in reading 
import json 
x = {
    "name" : "mudassir" ,
    "age" : 20 ,
    "married" : False ,
    "divorced" : True ,
    "children" : ("usman" , "fatima") ,
    "cars" : [
        {"model" : "BMW" , "color" : "white"} ,
        {"model" : "mercz" , "color": "black"}
    ]
}

y = json.dumps(x,indent=4)
print(y)

#also we can use the separator method to separate the items
import json

x = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

# use . and a space to separate objects, and a space, a = and a space to separate keys from their values:
print(json.dumps(x, indent=4, separators=(". ", " = ")))


#we can also make it sort form like arrange 
import json

x = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

# sort the result alphabetically by keys:
print(json.dumps(x, indent=4, sort_keys=True))"""


#Python RegEx
#A RegEx, or Regular Expression, is a sequence of characters that forms a search pattern.
#RegEx can be used to check if a string contains the specified search pattern.
#RegEx Module
#Python has a built-in package called re, which can be used to work with Regular Expressions.
#Import the re module
import re 
txt = "The rain in Spain"
x = re.search("^The.*Spain$",txt)
if x:
    print("Valid")
else:
    print("Invalid")


#findall function will search the data and collect them and return them in list form 
import re
txt = "The rain in Spain"
#Find all lower case characters alphabetically between "a" and "m":
x = re.findall("[a-m]", txt)
print(x)

#\d will return numbers like decimals 
import re
txt = "I have 20 apples and 34 bananas"
#Find all lower case characters alphabetically between "a" and "m":
x = re.findall("\d", txt)
print(x)

#.. will find numbers
import re
txt = "hello planet"
x = re.findall("he..o",txt)
print(x)

#we can start with ^ this 
import re 
txt = "hello planet"
x = re.findall("^hello", txt)
if x:
    print("yes its present")
else:
    print("no match")

#we can ends with $ this
import re
txt = "hello planet"
x = re.findall("planet$",txt)
if x:
    print("Yes its ends with this")
else:
    print("nope not ends with this")

# *	 Zero or more occurrences
import re
txt = "hello planet"
#Search for a sequence that starts with "he", followed by 0 or more  (any) characters, and an "o":
x = re.findall("he.*o", txt)
print(x)

# + one or more occureneces
import re
txt = "hello planet"
#Search for a sequence that starts with "he", followed by 1 or more  (any) characters, and an "o":
x = re.findall("he.+o", txt)
print(x)

# ? zero or one occurences
import re
txt = "hello planet"
x = re.findall("he.?o",txt)
print(x)

# we can Exactly find the specified number of occurrences using .{} 
import re
txt = "helllllo planet"
x = re.findall("he.{5}o",txt)
print(x)

# at least one match will be true using |--- means Either or
import re 
txt = "hello i am there foryou will you guide me "
x = re.findall("hello|there",txt)
print(x)
if x:
    print("yes at least one match")
else:
    print("no match")



#Flags
#You can add flags to the pattern when using regular expressions
#\w includes A-Z,a-z,0-9,underscore ___
import re
txt = "Aland"
print(re.findall("\w",txt,re.ASCII))    #ascii letters include A-Z,a-z,0-9,underscore ___
print(re.findall("\w",txt))
print(re.findall("\w",txt,re.A))        #A same as ASCII ltters


#Returns debug information
import re 
txt = "love spain"
print(re.findall("spain",txt,re.DEBUG))

#dotall also use as S
import re
txt = """hi 
my
name
is 
mudassir"""
print(re.findall("me.is",txt,re.DOTALL))
print(re.findall("me.mudassir",txt))
print(re.findall("me.is",txt,re.S))


#Case-insensitive matching
import re 
xt = "i love Spain"
print(re.findall("spain",xt,re.IGNORECASE))
print(re.findall("spain",xt,re.I))


#Returns only matches at the beginning of each line
import re 
xt = """there
aint
rain 
in 
spain"""
print(re.findall("^ain",xt,re.MULTILINE))
print(re.findall("^ain",xt))
print(re.findall("^ain",xt,re.M)) 

#Returns Unicode matches
import re
xt = "Åland"
print(re.findall("\w",xt,re.UNICODE))
print(re.findall("\w",xt,re.U))


import re 
pattern = r"[A-Z]yclone"
text = """Cyclone and Dyclone and Zyclone"""
match = re.findall(pattern,text)
print(match)

