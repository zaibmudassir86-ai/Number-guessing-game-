class employee:
    num_of_ems = 0
    amount_raise = 1.04
    def __init__(self,first,last,pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"
        employee.num_of_ems += 1
    def fullname(self):
        return f"{self.first} {self.last}"
    def raise_amount(self):
        self.pay = int(self.pay * self.amount_raise)

print(employee.num_of_ems)
emp_1 = employee("syed","mudassir",3400)
emp_2 = employee("umair","rashid",2300)
emp_3 = employee("saboor","syed",1200)
print(emp_1.last)
print(emp_2.pay)
print(emp_3.email)
print(emp_3.fullname())
print(employee.fullname(emp_3))
emp_2.amount_raise
print(emp_2.amount_raise)
print(emp_1.__dict__)
print(employee.num_of_ems)


#example 1 of a student (easy problem)
class student():
    def __init__(self,name,rollnum):
        self.name = name
        self.rollnum = rollnum
s1 = student("Mudassir",232)
s2 = student("Maddy",101)
print(s1.name)
print(s2.rollnum)


#example 2 of a car (medium problem)
class car:
    def __init__(self,brand,model,year):
        self.brand = brand
        self.model = model
        self.year = year
    def info(self):
        return f"{self.brand} {self.model} {self.year}"
c1 = car("toyota","corolla",2024)
c2 = car("mercedes","benz",1984)
print(car.info(c1))
print(c1.info())
print(c2.year)

#example 3 of a bank_acc (hard problem) from myself(wrong)
class Bank_acc:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        balance = 0
        balance += amount
    def withdraw(self,amount):
        balance = 1300
        balance -= amount
    def show_balance(balance):
         return balance
acc1 = Bank_acc("mudassir",1000)
print(acc1.deposit(500))
print(acc1.withdraw(200)) 

#above exapmle from chatgpt (correct)
class Bank_acc:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def show_balance(self):
        return self.balance


acc1 = Bank_acc("mudassir", 00.90)

acc1.deposit(23456)
acc1.withdraw(20078)
print(acc1.show_balance())

#today topic is class and instance variable
class car:
    wheels = 4 #class variable
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
c1 = car("toyota",2001)
c2 = car("mercedez",2002)
c1.wheels = 6 #insatnce variable
car.wheels = 8
print(c1.__dict__)
print(c2.__dict__,c2.wheels)
print("wheels :",c2.wheels,"Brand :",c2.brand,"model :",c2.model)
print(car.wheels)

#problem 1 easy mood
class student:
    school = "ABC school"
    def __init__(self,name):
        self.name = name
s1 = student("ali")
s2 = student("ahmad")
print(s1.name,s1.school)
print(s2.name,s2.school)

#problem 2 easy mood
class Counter:
    count = 0
    def __init__(self,name):
        self.name = name
        Counter.count += 1
print(Counter.count)
o1 = Counter("ali")
o2 = Counter("aslam")
o3 = Counter("alina")
o4 = Counter("aina")
o5 = Counter("asim")
print(Counter.count)

#problem 3 hard mood
class Laptop:
    ram = "8GB"
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price
l1 = Laptop("HP",50000)
l2 = Laptop("DELL",70000)
l3 = Laptop("LENOVO",34000)
l1.ram = "16GB"
l2.ram = "32GB"
print(l1.ram)
print(l2.ram)
print(l3.ram)

#today work day 3 is instance method
class student:
    def __init__(self,name):
        self.name = name
    def show_info(self): #instance method (having self argument)
        print(f"my name is {self.name}")
s1 = student("ali")
s2 = student("ahmad")
s1.show_info()
s2.show_info()

#easy practical example of instance method
class student:
    def __init__(self,name,marks):
        self.name = name 
        self.marks = marks
    def show_info(self):
        print(f"my name is {self.name} and my marks is {self.marks}")
s1 = student("Ali", 499)
s2 = student("anam",502)
s1.show_info()
s2.show_info()


#class method 
class Aimodel:
    version = "1.0"
    @classmethod
    def updated_model(cls,new_version):
        cls.version = new_version
Aimodel.updated_model("2.0")
print(Aimodel.version)

#medium practical example of class method
class university:
    total_students = 0
    def __init__(self,name):
        self.name = name
        university.total_students += 1
    @classmethod
    def show_total_students(cls):
        return cls.total_students
s1 = university("ali")
s2 = university("asim")
s3 = university("amir")
s4 = university("alina")
s5 = university("ahmad")
print(university.show_total_students())



#static method 
class datacleaner:
    @staticmethod
    def clean_data(text):
        return text.strip()
print(datacleaner.clean_data("   syed mudassir zaib  "))

#hard practical example of static method(take help from chatgpt)
class authen_sys:
    @staticmethod
    def validate_pass(password):
        return len(password) >= 6 and any(char.isdigit() for char in password)
print(authen_sys.validate_pass("hello1"))
print(authen_sys.validate_pass("ADMIN9"))
print(authen_sys.validate_pass("hell"))


#inheritence
class student:
    def __init__(self,name,roll_num,fname,address):
        self.name = name
        self.roll_num = roll_num
        self.fname = fname
        self.address = address
    def show_details(self):
        print(f"the name is {self.name} and his roll_num is {self.roll_num} and father name is {self.fname} and belongs to {self.address}")
class employee(student):
    def show_skills(self):
        print(f"the extra skills they have is python")
s1 = student("ali",233,"aslam","city")
s1.show_details()
s1 = employee("alina",234,"asif","rural")
s1.show_details()
s1.show_skills()


class Animal:
    def __init__(self,name):
        self.name = name
    def eat(self):
        print(f"{self.name} is Eating")
class dog(Animal):
    def bark(self):
        print("barking")
class cat(Animal):
    def cat_sound(self):
        print("meow")
a1 = Animal("puppy")
a1.eat()
a1 = dog("skubby")
a1.eat()
a1.bark()
a1 = cat("patty")
a1.eat()
a1.cat_sound()



class employee:
    def __init__(self,name,m_salary):
        self.name = name 
        self.m_salary = m_salary
    def details(self):
        print(f"the {self.name} has monthly salary is {self.m_salary}")
class manager(employee):
    def department(self):
        print("the department is Ai")
class developer(employee):
    def prog_lang(self):
        print("python is my 1st priority")
e1 = employee("ahmad",34000)
e1.details()
e2 = manager("salim",23900)
e2.department()
e2.details()
e3 = developer("alii",45000)
e3.details()
e3.prog_lang()

# class bank_account:
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance
#     def withdraw(self,amount):
#         self.balance -= amount
#     def deposit(self,amount):
#         self.balance += amount
# class savingsaccount(bank_account):

#copy from chatgpt
class BankAccount:
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited successfully.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Insufficient balance!")

    def show_balance(self):
        print(f"Account Holder: {self.holder}")
        print(f"Balance: {self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, holder, balance, interest_rate):
        super().__init__(holder, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"Interest of {interest} added.")


class CurrentAccount(BankAccount):
    def __init__(self, holder, balance, overdraft_limit):
        super().__init__(holder, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if self.balance - amount >= -self.overdraft_limit:
            self.balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Overdraft limit exceeded!")


# Savings Account
print("Savings Account")
savings = SavingsAccount("Maddy", 1000, 5)
savings.show_balance()
savings.deposit(500)
savings.withdraw(300)
savings.apply_interest()
savings.show_balance()

print("\nCurrent Account")
current = CurrentAccount("Ali", 1000, 500)
current.show_balance()
current.withdraw(1300)   # Allowed
current.show_balance()
current.withdraw(300)    # Not allowed
current.show_balance()


name = input("Enter your name :")
subject1 = "english"
subject2 = "maths"
subject3 = "science"
marks1 = int(input(f"Enter marks of {subject1} : out of 100:"))
marks2 = int(input(f"Enter marks of {subject2} : out of 100:"))
marks3 = int(input(f"Enter marks of {subject3} : out of 100:"))
obtained_marks = marks1 + marks2 + marks3
percentage = (obtained_marks / 300) * 100


if percentage >= 90:
    print("Grade : A+")
elif percentage >= 80:
    print("Grade : A")
elif percentage >= 70:
    print("Grade : B")
else:
    print("Grade : C")
print(f"Name: {name}")
print(f"OBTAINED Marks: {obtained_marks}")
print(f"Percentage: {percentage:.3f}%")
