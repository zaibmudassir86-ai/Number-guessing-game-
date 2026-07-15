"""def greet():
    print("Hello mudassir")
greet()
greet()
greet()
greet()
greet()


def nice_to_meet(name):
    print("Hello Maddy",name)
nice_to_meet("Ali")
nice_to_meet("Junaid")


def add_values(a,b):
    return a + b
add = add_values(332,234)
print(add)

def add_values(a,b):
    return a + b
print(add_values(332,234))


def multiply(number):
    return number * number / number + number
print(multiply(23))


def even_number(n):
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")
even_number(134)
even_number(143)

#default parameter
def ashraf(name="Sor"):
    print("Hello!",name)
ashraf("Ali")
ashraf()

#multiple assign 
def multiple(a,b):
    return a * b , a + b
print(multiple(2,3))

#keyword like order doesnt matter
def subtract(name,age):
    print(name,age)
subtract(age=78,name="Syed mudassir zaib")"""


# #*args and **kwargs
# def students(*names,**details):
#     print("names of students",names)
#     print("details of students",details)
# students("Mudassir","Samad","Ashraf",location="Lahore",Age=21,Height=5.9)


# #mini project for shopping 
# print("Welcome to our Shop ")
# def shopping_cart(*items,**customer_info):
#     print("Items u bought :",items,"first item :",items[0],"and", "last item :",items[-1])
#     print("Customer info:",customer_info)
#     print("How many items u bought:",len(items))
# shopping_cart("Watch","Belt","Pen","Drinks",name="Mudassir",location="lahore",Branch="Thokar")
# print("Thank u for coming !")

# #mini project for bank transcation process
# def Bank_account(*transactions,**user):
#     print("User info :",user)
#     print("Transactions history :",transactions)
#     print("Total money deposit :",sum(transactions))
#     print("H.T :",max(transactions))
#     print(f"M.T :{min(transactions):.3f}")
# Bank_account(1000,1200,67.9,3400,12000,5498,1234,67.845,1556778,name="Mudassir",Account="bussiness",Bank="Meezan")

# #Scope local variable and global variable
# x = 10.1 #global
# def inner():
#     x=10.0 #local
#     print(x)
# inner()
# print(x)

# #nested function
# def outer():
#     def inner():
#         print("Inside inner")
#     inner()
# outer()

# #nested function another example
# def outer():
#     print("Start")
#     def inner():
#         print("Inner")
#     inner()
#     print("End")
# outer()


# # map() and filter() and 
# add = lambda a,b: a +b
# print(add(1112,3234))


# square = lambda x:x**2
# print(square(11))

# even_numbers = lambda x: x % 2 == 0 
# print(even_numbers(16))

# odd_numbers = lambda x: x % 2 != 0
# print(odd_numbers(11))


# def factorail(n):
#     if n == 1:
#         return 1
#     return n * factorail(n-1)
# print(factorail(7))

# def nums():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5
# z = [x*x for x in nums()]
# print(z)

# def even_nums():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5
#     yield 6
#     yield 7
#     yield 8
#     yield 9
#     yield 10
# for i in even_nums():
#     if i % 2 == 0:

#         print("Even num",i)


# def cube_nums():
#     for z in range(1,8):
#         if z**3 > 50:
#             yield z**3
# for z in cube_nums():
#     print(z)



# def square_even():
#     for i in range(1,11):
#         if i%2==0:
#             yield i*i
# for i in square_even():
#     print(i)


# #Decorator
# def deco(func):
#     def wrap():
#         print("Start")
#         func()
#         print("Finish")
#     return wrap
# @deco
# def hi():
#     print("Hello world")
# hi()


# def decorator(func):
#     def rap():
#         print("please wait....")
#         func()
#         print("Done!")
#     return rap
# @decorator
# def calculate():
#     a = 5 + 5
#     print(f"5 + 5 = {a}")
# calculate()

# #decorator
# def recorator(funcc):
#     def wwrap(name,age):
#         print("Program statred")
#         funcc(name,age)
#         print("Program ended")
#     return wwrap
# @recorator
# def student(name,age):
#     print(name,age)
# student(name="Name:Mudassir",age="Age:21")


#Closures 
def greeting(name):
    def print_hello():
        print("Hello",name)
    return print_hello
person_1 = greeting("mudassir")
person_2 = greeting("Ashraf")
person_1()
person_2()

def outer(balance):
    def inner(amount):
        nonlocal balance
        balance += amount
        print("Balance",balance)
    return inner
func = outer(1000)
func(1200)
func(300)
func(500)


def password_checker(password):
    def password_katal(user_pass):
        if user_pass == password:
            print("Access granted")
        else:
            print("wrong pass")
    return password_katal
pass_1 = password_checker("1234")
pass_1("1111")
pass_1("1233")
pass_1("1234")


def game_score(score):
    def play(points):
        nonlocal score
        score += points
        print("Score :",score)
    return play
player = game_score(0)
player(10)
player(5)
player(20)


def bank_acc(balance):
    def transac(action,amount):
        nonlocal balance
        if action == "withdraw":
            balance -= amount
        elif action == "deposit":
            balance += amount
        print("balance :",balance)
    return transac
new_func = bank_acc(5000)
new_func("withdraw",1000)
new_func("deposit",500)
new_func("withdraw",4000)


def students_marks(marks):
    def check_marks(action,total):
        nonlocal marks
        if marks > 50:
            if action == "add":
                marks += total
        elif marks < 50:
            if action == "subtract":
                marks -= total
        print("marks",marks)
    return check_marks
neww_func= students_marks(50)
neww_func("add",50)
neww_func("add",300)


def add_balance(amount):
    def another(balance):
        nonlocal amount
        amount += balance
        print(amount)
    return another
add=   add_balance(0)
add(123)
add(234)

