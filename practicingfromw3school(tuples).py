#tuples
"""my_tuple = ("apple" , "cherry" , "banana" , "watermelon")
print(my_tuple)

mytuple = ("watermelon")
print(mytuple)
print(type(mytuple))

mytuple = ("watermelon" , )
print(mytuple)
print(type(mytuple))

my_tuple = ("apple" , "cherry" , "banana" , "watermelon")
print(len(my_tuple))

my_tuple = ("apple" , "cherry" , "banana" , "watermelon")
print(type(my_tuple))

my_tuple = ("apple" , "cherry" , "banana" , "watermelon" , "rose")
if "apple" in my_tuple:
    print("yes it has apple")
else : "bangan" not in my_tuple
print("yes not have")


print(my_tuple[4])
print(my_tuple[-2])
print(my_tuple[1:3])
print(my_tuple[-3:-1])
print(my_tuple[:3])
print(my_tuple[1:])

x = ("apple" , "kiwi" , "mango")
y = list(x)
y[1] = "banana"
z = tuple(y)
print(z)

x = ("apple" , "kiwi" , "mango")
y = list(x)
y.append("banana")
z = tuple(y)
print(z)
#one way for adding
x = ("apple" , "kiwi" , "mango")
y = ("watermelon" , )
add = x + y
print(add)
#second way for adding
x = ("apple" , "kiwi" , "mango")
y = ("watermelon" , )
x += y
print(x)

x = ("apple" , "kiwi" , "mango")
y = list(x)
y.remove("apple")
x = tuple(y)
print(x)

x = ("apple" , "kiwi" , "mango")
del x
print(x)

#unpacking 
fruits = ("apple" , "banana" , "seed")

(small, big , bigger) = fruits

print(small)
print(big)
print(bigger)


fruits = ("apple" , "banana" , "seed" , "kiwi" , "sparrow" , "dora")

(small, big , *bigger) = fruits

print(small)
print(big)
print(bigger)

fruits = ("apple" , "banana" , "seed")

(small, *big , bigger) = fruits

print(small)
print(big)
print(bigger)

fruits = ("apple" , "banana" , "seed" , "hoor" , "saad")

(*small, big , bigger) = fruits

print(small)
print(big)
print(bigger)"""

#looping 

paper = ("english" , "urdu" , "pakstudy" , "islamiat")
for x in range(len(paper)):
    print(paper[x])

paper = ("english" , "urdu" , "pakstudy" , "islamiat")
for i in paper:
    print(i)


paper = ("english" , "urdu" , "pakstudy" , "islamiat")
i = 0
while i < len(paper):
    print(paper[i])
    i += 1



#join tuples
paper = ("english" , "urdu" , "pakstudy" , "islamiat")
subject = ("assa" , "dbwei" , "bciuwe")
new = paper + subject
print(new)


paper = ("english" , "urdu" , "pakstudy" , "islamiat")
new = paper * 3
print(new)








