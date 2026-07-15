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
print(function(12,43,65,755,874,34,65))"""


def function(*numbers):
    if len(numbers) == 0:
        return None
    max_number = numbers[0]
    for num in numbers:
        if num > max_number:
            max_number = num
    return max_number
        
print(function(3,4,5,7,5,123,435))







