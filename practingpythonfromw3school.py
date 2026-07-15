"""name = input("your name is :")
age = input("your age is :")
city = input("Your city name :")
fav_num = input("Your fav num :")


age = int(age)
fav_num = int(fav_num)

print("Hi" , name , "You are :" , age , "years old" , "you livr in" , city , "and your fav num is" , fav_num )
print("----------------------------------------------------------------------------------------------------")
print("Thank you i am python")


name = "mudassir"
age = 19
print(name)

print(f"my name is {name}")
print(name + str(age) )
print("my name is" , name)


for x in "apple  ":
    print(x)
for y in "banana  ":
    print(y)
for z in "orange":
    print(z)

#in keyword are checking that the data are present here are not
txt = "My name is syed mudassir zaib"
print("syed" in txt)
print("like" in txt)


txt = "i am learner"
if "am" in txt:
    print("yes present")
if "have" not in txt:
    print("no present")

a = "syedxmudassir"
print(a[2:5])
a = "syedxmudassir"
print(a[2:])
a = "syedxmudassir"
print(a[:12])
a = "syedxmudassir"
print(a[ -6 :-2])

a = " Syed mudassir "
print(a.upper())
print(a.lower())
print(a.strip())
print(a.replace("S" , "X"))
print(a.split())

a = "Hello"
b = "World"
c1 = a + b
c2 = a + " " + b
print(c1); print(c2)


age = 23
my_info = (f"my name is mudassir, and i am {age} years")
print(my_info)

age = 23
my_info = (f"my name is mudassir, and i am {age:.3f} years")
print(my_info)


age = 23
my_info = "i am mudassir, my age is " + str(age) + " years old"
print(my_info)

price = 45
data = f"the price of x {price:.2f} dollars"
print(data)


my_info = (f"my name is mudassir, and i am {20 * 10} years")
print(my_info)


print(10 == 10)
print(10 < 0)
print(10 > 9)


a = 3
b = 2

if a>b:
    print("a is graeter than b")
if a == b:
    print("a is equals to b")
else:
    print("a is smaller than b")

class student():
    def __len__(self):
        return 0
std = student()
print(bool(std))

class student():
    def __len__(self):
        return 1
std = student()
print(bool(std))



def myname():
    return True
print(myname())

def myname1():
    return False
print(myname1())

def myname():
    return True
if myname():
    print("Yes")
else:
    print("No")

def myname():
    return False
if myname():
    print("Yes")
else:
    print("No")


x = "200"
print(isinstance(x, str))

x = 22
print(isinstance(x, int))


x = 22
print(isinstance(x, float))

x = 12.00
print(isinstance(x, float))


sum1 = 150 + 100
sum2 = sum1 + 100
sum3 = sum1 + sum2

print(sum1)
print(sum2)
print(sum3)


x = 4
y = 3

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x // y)
print(x**y)


x = 5
x += 3
print(x)

x = 5
x -= 3
print(x)

x = 5
x *= 3
print(x)

x = 5
x %= 3
print(x)

x = 5
x /= 3
print(x)

x = 5
x //= 3
print(x)

x = 5
x **= 3
print(x)


#bitwise And &
x = 2 #binary 0010
x &= 6 #binary 0110
#add them both 0010 and that is exact equals to 2 so it returns 2
print(x)


#bitwise OR |
x = 23
x |= 11
print(x)


#bitwise XOR ^
x = 9
x ^= 4
print(x)

#bitwise right shift >>
x = 800
x >>= 2
print(x)

#bitwise left shift <<
x = 12
x <<= 4
print(x)

#warlus operator
print(x := 4)
print(x := 2)

if (x := 5) >3:
    print(x)
elif (x := 3) == 3:
    print(x)

numbers = [1,2,3,4,5]
count = len(numbers)
if(count > 3):
    print(f"my count are {count} elements")
if(count := len(numbers)) > 3:
    print(f"my count are {count} elements")


x = 15
y = 3

print(x>y)
print(x<y)
print(x==y)
print(x!=y)
print(x>=y)
print(x<=y)

x = 5
print(2 < x < 6)
print(2 < x and x > 10)

x = 6
print(1 < x and x < 7)
print(1 < x or x > 7)
print(not(1 < x or x > 7))
print(x > 0 and x == 6)


#the main difference is here btw "is"--- used for identity and "=="--- used for checking values that are assign to both sides
x = [1,2]
y = [1,2]
z = x = y

print(x is y , "1")
print(x is z , "2")
print(x is not y, "3")
print(x is not z, "4")
print(x == y , "5")
print(x != z , "6")
print(x != y , "7")


x = [ "apple" , "banana" , "orange"]
if "apple" in x:
    print("yes")
else:
    print("no")

x = [ "apple" , "banana" , "orange"]
if "apple" not in x:
    print("yes")
else:
    print("no")

text = "hello world"
print("H" not in text)

#bitwise And &
x = 2 #binary 0010
x &= 6 #binary 0110
#add them both 0010 and that is exact equals to 2 so it returns 2
print(x)


#bitwise OR |
x = 23
x |= 11
print(x)


#bitwise XOR ^
x = 9
x ^= 4
print(x)

#bitwise right shift >>
x = 800
x >>= 2
print(x)

#bitwise left shift <<
x = 12
x <<= 4
print(x)

print(5&6)
print(6|7)
print(5^9)

list = ["apple" , "banana" , "cherry" , 12 , 34.78 , True , False]
print(list) 
print(len(list))
print(type(list))
print(list[1])
print(list[3:6])
print(list[:6])
print(list[-4:-1])

mylist = ["apple" , "kiwi" , "cherry" , "banana" , "perseman" , "cucumber"]
mylist[1] = "orange"
print(mylist)

mylist = ["apple" , "kiwi" , "cherry" , "banana" , "perseman" , "cucumber"]
mylist[0:] = ["orange"]
print(mylist)

mylist = ["apple" , "kiwi" , "cherry" , "banana" , "perseman" , "cucumber"]
mylist[1:5] = ["orange" , "super"]
print(mylist)

mylist = ["apple" , "kiwi" , "cherry" , "banana" , "perseman" , "cucumber"]
mylist.insert(2, "banned")
print(mylist)


list = [1,3,4,6]
my_list = [5,7,8]
list.extend(my_list)
print(list)

list = [1,3,4,6]
my_list = (5,7,8)
list.extend(my_list)
print(list)

list = [1,3,4,6]
my_list = {5,7,8}
list.extend(my_list)
print(list)

list = ["apple" , "banana" , "kela"]
list.append("kwar")
print(list)

list = ["apple" , "banana" , "kela"]
list.remove("kela")
print(list)

list = ["apple" , "banana" , "kela"]
list.pop(1)
print(list)

list = ["apple" , "banana" , "kela"]
list.pop()
print(list)

list = ["apple" , "banana" , "kela"]
del list[2]
print(list)

list = ["apple" , "banana" , "kela"]
del list
print(list)

list = ["apple" , "banana" , "kela"]
list.clear()
print(list)


list = [1,2,3,4,5]
x = list.pop()
print(x)
print(list)


list = [1,2,3,4,5,6,7]
for x in list:
    print(x)

list = ["apple " , "banana" , "mango" , "orange"]
for i in range(len(list)):
    print(i ,":", list[i])

x = ["apple" , "banana" , "orange"]
for i in x:
    print(i)

x = ["apple" , "banana" , "orange"]
for i in range(len(x)):
    print(i ,x[i] )

x = ["apple" , "banana" , "orange"]
[print(i) for i in x]


x = ["apple" , "banana" , "orange" , "pineapple" , "mango" , "watermelon"]
i = 0
while i < len(x):
    print(x[i])
    i += 1

list = [1,2,3,4,5]
list1 = []
for x in list:
 if 1 in list:
    list1.append(x)
print(list1)


movies =["thrones" , "heropanti" , "dom" , "dom1" , "dom2"]
new_movies = []

for x in movies:
  if "t" in x:
    new_movies.append(x)
print(new_movies)

fruits = ["apple", "banana", "charry", "kawi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)

#list comprehension
list = ["apple " , "banana" , "mango" , "orange"]

new_list = [x for x in list if "m" in x]

print(new_list)


list = ["apple " , "banana" , "mango" , "orange"]

new_list =[x for x in list if x != "apple"]

print(new_list)

squares = [x**2 for x in range(1,6)]
print(squares)

star = [x for x in range(1,6)]
print(star)
 
list = ["1,2,34,5"]
star = []

for x in list:
  if "1" in x:
    star.append(x)

print("new star" , star)


list = ["mangoe", "apple" , "kela"]
star = [x for x in list if "e" in x]
print(star)

list = ["mangoe", "apple" , "kela" , "orange"]
star1 = [x for x in list if "kela" != x]
print(star1)


list = [x for x in range(11) if x<11]
print(list)

list = ["mangoe", "apple" , "kela"]
new_list = [x.upper() for x in list]
print(new_list)

list = ["mango" , "apple" , "anar" , "kiwi"]
new_list = []

for x in list:
    if "a" in x:
        new_list.append(x)
print(new_list)

list = ["mango" , "apple" , "anar" , "kiwi"]
newlist = [x for x in list if "a" in x ]
print(newlist)

list = ["mango" , "apple" , "anar" , "kiwi"]
newlist = [x for x in list if "a" not in x ]
print(newlist)

list = ["mango" , "apple" , "anar" , "kiwi"]
newlist = [x for x in list if x != "apple" ]
print(newlist)

list1 = ["mango" , "apple" , "anar" , "kiwi"]
new_list1 = [x for x in list1]
print(new_list1)

list2 = [x for x in range(11)]
print(list2)


list2 = [x for x in range(11) if x > 5]
print(list2)


list2 = [x for x in range(11) if x <= 5]
print(list2)

list = ["mango" , "apple" , "anar" , "kiwi"]
list2 = [x.upper() for x in list if "a" in x]
print(list2)

list = ["mango" , "apple" , "anar" , "kiwi"]
list2 = [x.upper() for x in list if "a"  not in x]
print(list2)

list = ["mango" , "apple" , "anar" , "kiwi"]
list2 = [x.capitalize() for x in list if "a" in x]
print(list2)

list = ["mango" , "apple" , "anar" , "kiwi"]
list2 = [x.casefold() for x in list if "a" in x]
print(list2)

list = ["mango" , "apple" , "anar" , "kiwi" , "watermelon" , "orangeo"]
list2 = [x.endswith("o") for x in list if "a" in x]
print(list2)

list = ["spam" , "ham" , "spam" , "ham"]
new = [1 if x == "spam"  else 0 for x in list]
print(new)


list = ["mango" , "apple" , "anar" , "kiwi" , "watermelon" , "orangeo" , "apple"]
list5 = [x if x != "apple" else "mana" for x in list]
print(list5)


list = [ "apple" , "Apple" , "banana" , "aury"]
list.sort()
print(list)

list = [ "apple" , "Apple" , "banana" , "aury"]
list.sort(reverse=True)
print(list)

list = [ "apple" , "Apple" , "banana" , "aury"]
list.reverse()
print(list)

list2 = [ "apple" , "Apple" , "banana" , "aury"]
mylist1 = list2.copy()
print(mylist1)


thislist1 = [ "apple" , "Apple" , "banana" , "aury"]
mylist = list(thislist1)
print(mylist)

mudassir_list = [ "apple" , "Apple" , "banana" , "aury"]
new_list = mudassir_list[:]
print(new_list)"""


#joining list 
list1 = ["apple" , "banana" , "mango"]
list2 = ["mana" , "kela" , "aam"]
list3 = list1 + list2
print(list3)


list1 = ["apple" , "banana" , "mango"]
list2 = [1,2,3,4]
for x in list2:
    list1.append(x)
print(list1)


list1 = ["apple" , "banana" , "mango"]
list2 = [1,2,3,4]
list1.extend(list2)
print(list1)

list1 = ["apple" , "banana" , "mango"]
list3 = [1,2,3,4]
list2 = ["mana" , "kela" , "aam"]
list1.append(list3)
print(list1)



