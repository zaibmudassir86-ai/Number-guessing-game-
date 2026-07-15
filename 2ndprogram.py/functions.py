"""#functions 
def myfunction_name():
    print("syed mudassir zaib")
myfunction_name()
myfunction_name()
myfunction_name()
myfunction_name()
myfunction_name()

#return your value
def farenheit_to_celsius(farenheit):
    return((farenheit - 32) *5/9)
print(farenheit_to_celsius(67))
print(farenheit_to_celsius(98))
print(farenheit_to_celsius(87))

#define your function and then your calling back function save in variables
def get_greeting():
  return "Hello from a function"

message = get_greeting()
print(message)


#directly callig
def get_greeting():
  return "Hello from a function"

print(get_greeting())

#if a function have not return statement it will print none 
def my_name():
   "hello how its going"
print(my_name())

#arguments in functions
#return
def my_function(fname):
   return(fname , "zaib")
print(my_function("syed"))
print(my_function("Mudassir"))
print(my_function("saboor"))

#print
def my_function(fname):
   print(fname , "zaib")
my_function("syed")
my_function("Mudassir")
my_function("saboor")


#parameters and arguments
#parameter is written in function definition and argumnet is written in function calling
def my_function(fname): #here name is parameter
   print(fname , "zaib")
my_function("syed") #here syed is argument


#just for spacing
def my_name(fname , mname , lname):
   print(fname , mname , lname)
my_name("syed" ," mudassir" ," zaib")

def my_name(fname , mname , lname):
   print(fname + mname + lname)
my_name("syed" , " mudassir" , " zaib")

def my_name(fname , mname , lname):
   print(fname + " " + mname + " " + lname)
my_name("syed" , "mudassir" , "zaib")
my_name("syed" , "muslim" , "shah")
my_name("syed", "samad" , "rahim")



def my_function(name = "friend"):
   print("Hello" , name)
my_function("syed")
my_function("mudassir")
my_function("muslim")
my_function()

#example 1
def my_city(city = "Swat"):
   print("I am from city :" , city)
my_city()
my_city("lahore")
my_city("karachi")


#example 2
def my_age(age = 18):
   print("age :" , age)
my_age(32)
my_age()
my_age(23)


def my_country(country = "Norway"):
   print("My country name is :" , country)
my_country("Sweden")
my_country("India")
my_country()


def my_function(animal , name):
   print("i have a " , animal)
   print("my" + "" + animal + "'s name is" , name)
my_function(animal=" dog" , name=" puppy")
my_function(animal=" sheperd" , name=" pugnacious")


def my_function(animal , name):
   print("i have a " , animal)
   print("my" + "" + animal + "'s name is" , name)
my_function(" dog" , " puppy")
my_function(" sheperd" ," pugnacious")



def my_dog(animal,name):
   print("i have a " , animal )
   print("and his name is :" , name)
my_dog("dog" , "jummy")


def my_pat(name , animal , age):
   print("I have a " , age , "years old " , animal , "named " , name)
my_pat("Jacky" , "Dog" , 5)


def my_function(fruits):
   for x in fruits:
      print(x)
my_fruits = ["apple" , "mango" , "cherry" , "banana"]
my_function(my_fruits)



def my_function1(person):
   print("name :" , person["name"])
   print("age :" , person["age"])
my_dict = {"name" : "mudassir" , "age" : 20}
my_function1(my_dict)


def my_calculator(x,y):
   return x + y
print(my_calculator(234,342))


def my_function():
   return ["apple" , "banana" , "mango"]
fruits = my_function()
print(fruits[0])
print(fruits[1])
print(fruits[2])


def my_function():
   return(10,20)
x,y = my_function()
print("X :" , x)
print("Y :" , y)

#Positional only arguments ,/
def my_function(name,/):
   print("Hello" , name) 
my_function("Mudassir")


#without positional only arguments
def my_function(name):
   print("Hello" , name)
my_function("mudassir zaib")


def my_function(name):
   print("Hello" , name)
my_function(name = "mudassir zaib")

#with postional only arguments and also using name keyword it will give error ,/ ITS WILL give us error
#def my_function(name,/):
#   print("Hello" , name)
#my_function(name = "MUDASSIR ZAIB AI")


#keyword only arguments
def my_function(*,name):
   print("Hey" , name)
my_function(name="mudassir bhai")

#without name keyword we will get error
#def my_function(*,name):
#  print("HEY", name)
#my_function("mudassir bhai")

#without writing * keyword arguments didnt show error
def my_function(name):
   print("hey" , name)
my_function("mudassir")


#arbitrary arguments *arguments
def my_function(*kids):
   print("The youngest child is " ,kids[1])
my_function("syed " , "mudassir ", "zaib " , "AI")

#The *args parameter allows a function to accept any number of positional arguments
def function(*mudassir):
   print("class of :", type(mudassir))
   print("1st argument :",mudassir[0])
   print("2nd argument:", mudassir[1])
   print("3rd argument :", mudassir[2])
   print("All argument is :", mudassir)
function("syed" , "mudassir", "zaib")


#Using *args with Regular Arguments
def function(greeting,*names):
   for x in names:
      print(greeting,x)
function("Assalam-o-alikum" , "syed " , "mudassir" , "zaib")

#example with *arguments
#a function that calculate the sum of any numbers of values
def function(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total
    
print(function(12,32,43,2,43,54,56,87,8,87))
print(function(34))
print(function(12,43,65,755,874,34,65))


def function(*numbers):
    if len(numbers) == 0:
        return None
    max_number = numbers[0]
    for num in numbers:
        if num > max_number:
            max_number = num
    return max_number
        
print(function(3,4,5,7,5,123,435))


#arbitrary keyword arguments **kwargs
def function(**kids):
    print("His last name is :", kids["lname"])

function(fname="Syed" , lname= "mudassir")

#**kw-args
def function(**my_info):
    print("type " , type(my_info))
    print("name is :" , my_info["name"])
    print("age is :" , my_info["age"])
    print("All data :" , my_info)
function(name="mudassir" , age=20 , )



#Using **kwargs with Regular Arguments
def function(username , **detalis):
    print("USername:" , username)
    print("Additional details :")
    for key,value in detalis.items():
        print("" , key , ":" , value)
function("Syed mudassir zaib" , age=20 , city="Swat" , where="Manglor" , cast="Syed")


#Combining regular arguments and positional *args and  keyword **kwargs
def function(title,*args , **kwargs):
    print("Title is :" , title)
    print("Positional arguments is :" , args)
    print("keyword argument :" , kwargs)

function("User-info" , "syed mudassir" , "muslim" , skills="coding" , city="swat" , background="Middle")


#Unpacking Lists with *

def function1(a,b,c):
    return a+b+c
numbers = [3,4,2]
result = function1(*numbers)
print(result)

#same as upper
def function(a,b,c):
    return a + b + c
print(function(2,3,4))



#Unpacking Dictionaries with **
def function(fname,lname):
     print("hello" , fname , lname)
message={"fname" : "mudassir" , "lname" :"swat"}
function(**message)

#second method
def function(fname,lname):
	print("Hello" , fname , lname)
    
function("mudassir" , "zaib")


#example like mini_project in *args and **kwargs
def make_tea(*ingredients, **options):

     print("ingredients :")
     for items in ingredients:
          print("-", items)

     print("\nOptions")
     for key,value in options.items():
          print(f"{key}:{value}")
make_tea("Milk" , "Water" , "Black-leaves" , to="Ali" , sweetness="Medium" , color="peel-black")


#python scope
#local function scope 
def my_func():
     x = 300
     print("X IS :" , x)
my_func()


#function inside function
def my_function():
   x = 299
   def my_inner():
       print("X is :" , x)
   my_inner()
my_function()


#global function
x= 300
def myfunc():
   print(x)
myfunc()

print(x)


#global and local variable inside and outside a function
x = 300
def my_func():
   x = 299
   print(x)
my_func()

print(x)


#if we declare global we can access it from everywhere
def myfunc():
  global x
  x = 300

myfunc()

print(x)

#we access it from inside the loop or either outside the loop
def myfunc():
    global x 
    x =200
    print(x)
myfunc()

print(x)

#To change the value of a global variable inside a function, refer to the variable by using the global keyword
x = 300
def myfunc():
  global x
  x = 200

myfunc()
print(x)

#Nonlocal Keyword
#The nonlocal keyword is used to work with variables inside nested functions.
#The nonlocal keyword makes the variable belong to the outer function
def myfunc():
  x = "muslim"
  def myfunc1():
    nonlocal x
    x = "mudassir"
  myfunc1()
  return x
print(myfunc())

#LEGB Rule
#Python follows the LEGB rule when looking up variable names, and searches for them in this order:
#Local - Inside the current function
#Enclosing - Inside enclosing functions (from inner to outer)
#Global - At the top level of the module
#Built-in - In Python's built-in namespace
x = "Zaib"
def outer():
  x = "Mudassir"
  def inner():
    x = "Syed"
    print(x)
  inner()
  print(x)
outer()
print(x)

#Python Decorators
#Decorators let you add extra behavior to a function, without changing the function's code.
#A decorator is a function that takes another function as input and returns a new function.
#Basic Decorator
#Define the decorator first, then apply it with @decorator_name above the function
def lowercase(func):
    def inner():
        return func().lower()
    return inner
@lowercase
def my_func():
    return "HELLO MUDASSIR"
print(my_func())


#one exaple of this above like they will return "From syed family"
def add_cast(func):
    def my_inner():
        return func() + " From syed family"
    return my_inner
@add_cast
def my_func1():
    return "Hello Mudassir"
print(my_func1())
  
#another easy way like we will try without adding inner function
def add_cast(func):
        return func() + " From syed family"
@add_cast
def my_func1():
    return "Hello Mudassir"
print(my_func1)


#A decorator can b#Multiple Decorator Callse called multiple times. Just place the decorator above the function you want to decorate.
def add_pefix(func):
     def inner():
          return ">>>" + func()
     return inner
@add_pefix
def mfunc():
     return " Hello mudassir"

@add_pefix
def myfunc():
     return " Why not u , you gott the brain and each and everything like other humanbeings "
print(mfunc())
print(myfunc())


#Arguments in the Decorated Function
#Functions with arguments can also be decorated
def repeat_output(func):
     def inner(x):
          return func(x) * 3 
     return inner
@repeat_output
def my_func(name):
     return " \nHello" + name
print(my_func(" Mudassir"))


#*args and **kwargs
def change_case(func):
     def inner(*args,**kwargs):
          return func(*args,**kwargs).upper()
     return inner
@change_case
def my_funcc(name):
     return "Hello" + name
print(my_funcc(" Mudassir"))

#we can also add **kwargs like city="lahore"
def change_case(func):
     def inner(*args,**kwargs):
          return func(*args,**kwargs).upper()
     return inner
@change_case
def my_funcc(name , city):
     return "Hello" + name + city 
print(my_funcc(" Mudassir" , city=" from Lahore"))



#Decorator With Arguments
#Decorators can accept their own arguments by adding another wrapper level.
def add_symbol(n):
     def decorator(func):
          def inner():
               if n == 1:
                    a = "***" + func() + "***"
               else:
                    a = "###" + func() + "###"
               return a
          return inner
     return decorator
@add_symbol(2)
def func1():
     return  " Hello MUdassir "

@add_symbol(1)
def func2():
     return " good bye! "

print(func1())
print(func2())


#Multiple Decorators
#You can use multiple decorators on one function.
#This is done by placing the decorator calls on top of each other.
#Decorators are called in the reverse order, starting with the one closest to the function.
def add_stars(func):
     def inner():
          return "***" + func() + "***"
     return inner
def reverse_text(func):
     def inner1():
          return func()[::-1]
     return inner1
@add_stars
@reverse_text
def myfunction():
     return "MUDASSIR"
print(myfunction())


#Preserving Function Metadata
#Functions in Python has metadata that can be accessed using the __name__ and __doc__ attributes
def my_function():
     return "have a good day"
print(my_function.__name__)


#But, when a function is decorated, the metadata of the original function is lost
def func(func):
     def inner():
          return func().upper()
     return inner
@func
def myfun():
     return "have a good day"
print(myfun.__name__)

#Import functools.wraps to preserve the original function name and docstring
import functools

def changecase(func):
  @functools.wraps(func)
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)

#Lambda Functions
#A lambda function is a small anonymous function.
#A lambda function can take any number of arguments, but can only have one expression.
#Syntax
#lambda arguments : expression
#The expression is executed and the result is returned
x = lambda a : a + 10
print(x(10))

#multiply argument a with b
x = lambda a,b : a * b 
print(x(6,8))

x = lambda a,b,c : a + b + c
print(x(38,54,34))

#Why Use Lambda Functions?
#The power of lambda is better shown when you use them as an anonymous function inside another function.
#Say you have a function definition that takes one argument, and that argument will be multiplied with an unknown number:
def myfunc(n):
  return lambda a : a * n


#Use that function definition to make a function that always doubles the number you send in:
def my_func(n):
    return lambda a : a * n
mydoubler = my_func(2)
print(mydoubler(10))

#Use that function definition to make a function that always triples the number you send in:
def my_func(n):
   return lambda a : a * n
mytripler = my_func(3)
print(mytripler(11))


#we can also use same function definition for two functions
def my_func(n):
	return lambda a : a * n
    
mydoubler = my_func(2)
mytripler = my_func(3)

print(mydoubler(11))
print(mytripler(11))


#Lambda with Built-in Functions
#Lambda functions are commonly used with built-in functions like map(), filter(), and sorted().
#Using Lambda with map()
#The map() function applies a function to every item in an iterable
numbers = [1,2,3,4,6,7,8]
double_numbers = list(map(lambda a : a *2 , numbers ))
print(double_numbers)

#Using Lambda with filter()
#The filter() function creates a list of items for which a function returns True
numbers = [1,2,3,4,6,7,8]
even_numbers = list(filter(lambda a : a%2== 0 , numbers ))
print(even_numbers)

#Using Lambda with sorted()
#The sorted() function can use a lambda as a key for custom sorting
numbers = ["apple" , "banana" , "pie" , "cherry" , "watermelon" , "grapes"]
sorting_numbers = sorted(numbers , key=lambda x : len(x))
print(sorting_numbers)

#Sort a list of tuples by the second element
words = [("mudassir" , 20) , ("mualim" , 24) , ("samad" , 18)]
sorting= sorted(words , key=lambda x : x[1])
print(sorting)

#mini from chatgpt we will see this later
# Student data
students = [
    ("Ali", [78, 85, 90, 88, 76]),
    ("Sara", [65, 70, 72, 68, 60]),
    ("Ahmed", [45, 50, 48, 52, 46]),
    ("Ayesha", [90, 92, 95, 93, 91])
]

# Lambda functions
total_marks = lambda marks: sum(marks)
percentage = lambda total: (total / 500) * 100
grade = lambda p: "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "Fail"
status = lambda p: "Pass" if p >= 40 else "Fail"
scholarship = lambda p: "Eligible" if p >= 85 else "Not Eligible"

# Processing results
for name, marks in students:
    total = total_marks(marks)
    perc = percentage(total)
    grd = grade(perc)
    stat = status(perc)
    schol = scholarship(perc)

    print("Name:", name)
    print("Total Marks:", total)
    print("Percentage:", round(perc, 2))
    print("Grade:", grd)
    print("Status:", stat)
    print("Scholarship:", schol)
    print()

#Recursion
#Recursion is when a function calls itself.
#Recursion is a common mathematical and programming concept. It means that a function calls itself. This has the benefit of meaning that you can loop through data to reach a result.
#The developer should be very careful with recursion as it can be quite easy to slip into writing a function which never terminates, or one that uses excess amounts of memory or processor power. However, when written correctly recursion can be a very efficient and mathematically-elegant approach to programming.
def recursion(n):
    if n <= 0:
        print("DOne !")
    else:
        print(n)
        recursion(n - 1)
recursion(5)   

#Base Case and Recursive Case
#Every recursive function must have two parts:
#A base case - A condition that stops the recursion
#A recursive case - The function calling itself with a modified argument
#Without a base case, the function would call itself forever, causing a stack overflow error.
def factorail(n):
    #base case
    if n == 0 or n == 1:
        return 1
    #recursive case
    else:
        return n * factorail(n - 1)
print(factorail(6))

#Fibonacci Sequence
#The Fibonacci sequence is a classic example where each number is the sum of the two preceding ones. The sequence starts with 0 and 1:
#0, 1, 1, 2, 3, 5, 8, 13, ...
#The sequence continues indefinitely, with each number being the sum of the two preceding ones.
#We can use recursion to find a specific number in the sequence
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(9))


#Recursion with Lists
#Recursion can be used to process lists by handling one element at a tim#e
def sum_list(numbers):
    if len(numbers) == 0:
        return 0
    else:
        return numbers[0] + sum_list(numbers[1:])
list = [1,2,3,4,5,6,7,8,9,10]
print(sum_list(list))

#Find the maximum value in a list
def find_max(numbers):
  if len(numbers) == 1:
    return numbers[0]
  else:
    max_of_rest = find_max(numbers[1:])
    return numbers[0] if numbers[0] > max_of_rest else max_of_rest

my_list = [30, 7, 2, 9, 11]
print(find_max(my_list))

#Find the minimum value in a list
def min_num(numbers):
   if len(numbers) == 1:
      return numbers[0]
   else:
      min_of_rest=min_num(numbers[1:])
      return numbers[0] if numbers[0] < min_of_rest else min_of_rest
list = [6,23,33,54,34,87,65,76]
print(min_num(list))

#Recursion Depth Limit
#Python has a limit on how deep recursion can go. The default limit is usually around 1000 recursive calls
import sys
print(sys.getrecursionlimit())

#If you need deeper recursion, you can increase the limit, but be careful as this can cause crashes:
import sys
sys.setrecursionlimit(2000)
print(sys.getrecursionlimit())

#Python Generators
#Generators
#Generators are functions that can pause and resume their execution.
#When a generator function is called, it returns a generator object, which is an iterator.
#The code inside the function is not executed yet, it is only compiled. The function only executes when you iterate over the generator

def my_generator():
   yield 1
   yield 2
   yield 3
   yield 4
for value in my_generator():
   print(value)

#an example 
def square():
   yield 1*1
   yield 2*2
   yield 3*3
   yield 4*4
for value in square():
   print(value)

#The yield Keyword
#The yield keyword is what makes a function a generator.
#When yield is encountered, the function's state is saved, and the value is returned. The next time the generator is called, it continues from where it left off
def count_num(n):
   count = 1
   while count <= n:
      yield count
      count +=1
for value in count_num(5):
   print(value)


#Generators Saves Memory
#Generators are memory-efficient because they generate values on-the-fly instead of storing everything in memory.
#For large datasets, generators save memory
def large_sequence(n):
   for i in range(n):
      yield i
#this will not print a million number 
gen = large_sequence(1000000)
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))

#Using next() with Generators
#You can manually iterate through a generator using the next() function:
def simple():
   yield "syed"
   yield "mudassir"
   yield "zaib"
gen = simple()
print(next(gen))
print(next(gen))
print(next(gen))


#Generator Expressions
#Similar to list comprehensions, you can create generators using generator expressions with parentheses instead of square brackets:
list_compre = [x*x for x in range(6)]
print(list_compre)
#generator expression-creates a generator 
gen_exp = (x * x for x in range(11))
print(list(gen_exp))
#Using a generator expression with sum
total = sum(x * x for x in range(11))
print(total)


#Generators can be used to create the Fibonacci sequence.
#It can continue generating values indefinitely, without running out of memory
def fibonacci():
    a,b = 0,1
    while True:
        yield a
        a,b = b , a+b
gen = fibonacci()
for _ in range(20):
    print(next(gen))

#close() Method
#The close() method stops the generator:
#Example
def my_gen():
  try:
    yield 1
    yield 2
    yield 3
  finally:
    print("Generator closed")

gen = my_gen()
print(next(gen))
gen.close()



#send() Method
#The send() method allows you to send a value to the generator:
#Example
def echo_generator():
  while True:
    received = yield
    print("Received:", received)

gen = echo_generator()
next(gen) # Prime the generator
gen.send("Syed")
gen.send("Mudassir")
gen.send("Zaib")
#not done yet but i will try later

#return value ko return karta hai awr
#yield value ko pause



#extra work
def my_func():
    return "Hello world !"
print(my_func())
print(my_func())
print(my_func())
print(my_func())

#we can also make changes in it like in time of printing we can also make changes
def my_func():
    return "Hello world !"
print(my_func().capitalize())
print(my_func().upper())
print(my_func().lower())

#passing parameters and arguments
def my_func(n):
    return n*n
print(my_func(5))

#passing parameters and arguments
def mufunc(greeting):
    return greeting, "hello world" 
print(mufunc("mudassir"))

#passing parameters and arguments
def data(greeting,name,department,section="1D"):
    return (greeting,name,department,section)
print(data("Hello" , "mudassir" , "Ai student" ,"1F" ))
print(data("Hello" , "mudassir" , "Ai student" , ))

#writing positional and keyword argumnets
def student_info(*args,**kwargs):
    print(args)
    print(kwargs)
student_info("Maths", "bio" ,name="Mudassir" , department="Ai",papers=True)



#another way of writing positional and keyword arguments
def student_info(*args,**kwargs):
    print(args)
    print(kwargs)
courses=["Maths","bio"]
info={"name":"Mudassir" , "department":"AI", "papers":True}
student_info(*courses,**info)


def is_leap(year):
    if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
        print("Leap year")
    else:
        print("invalid")
is_leap(1997)



import mymodule
mymodule.greeting("Mudassir")"""


def greet(name):
    print("Hello",name)
greet("Ali")

def square(n):
    print(n*n)
square(12)

def add_num(a,b):
    print(a*b)
add_num(9,6)

def even_num(n):
    if n % 2 == 0:
        print("True")
    else:
        print("False")
even_num(45)

def largest(a,b):
    if a>b:
        print(a,"a is the larger")
    else:
        print(b,"b is larger")
largest(23,34)

def factorial(n):
    if n==1:
        return 1
    else:
        return n * factorial(n-1)
    
print(factorial(5))





def add(n):
    print(n*n)
add(9)


def add_num(n):
    return n*n
print(add_num(9))



def login():
    pass
    print("HELLO")
login()


def info(name,age,city):
    print(name,city,age)
info("ALI","lahore",19)

def info(**data):
    print(data)
info(name="mudassir",age=19)





print("welcoem mudasir")
print("Welcome to SE mudassir")
print("welcome Sir g mudassir")

def greet(name):
    print("MUdasir ",name)
    print(name,"to SE")
    print(name,"Sir g" )
greet("WElcome")


def calc_num(n):
    return n+n , n*n , n/n , n-n
print(calc_num(7))

