"""#multiwords variables names
# 1 camel case
myVariableName = 5  #each letter of each word starts with capiatl letter except 1st
print(myVariableName)

# 2 pascal case 
MyVariableName = 10
print(MyVariableName) #each letter of each word starts with capital letter

# 3 snake case
my_variable_name = 15
print(my_variable_name) #each word is separated from each other by underscore__


x = "awesome"
def myfunc():
    print("python is : " + x)
myfunc()


x = "awesome"

def myfunc():
    global x
    x = "fantastic"
    print("python is : " + x)
myfunc()
print("python is : " +x)


text = "i love python"
words = text.split()
print(words)
words1 = list(text)
print(words1) 

text = "1 2 3 4"
num = tuple(map(int , text.split()))
print(num)

loss = 2.3
accuracy = 3.7

print(f"loss: {loss} Accuracy: {accuracy}")"""



a = 6
b = "syed mudassir zaib"
print (a , b)


