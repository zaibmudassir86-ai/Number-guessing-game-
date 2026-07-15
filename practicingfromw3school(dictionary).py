dic = {
    "name" : "mudassir" ,
    "age" : 20 ,
    "department" : "Ai" ,
    "university" : "superior"
}
print(dic)



dic = {
    "name" : "mudassir" ,
    "age" : 20 ,
    "department" : "Ai" ,
    "university" : "superior" , 
    "year" : 2025 , 
    "year" : 2026
}
print(dic)
print(dic["name"])
print(dic["age"])
print(dic["department"])
print(dic["university"])

dic = {
    "name" : "mudassir" ,
    "age" : 20 ,
    "department" : "Ai" ,
    "university" : "superior" , 
    "year" : 2025 , 
    "year" : 2026 ,
    "color" : [1,3,5] ,
    "num" : ["red" , "white" , "blue"]
}
print(dic)

#dic() constructor
thisdic = dict(name = "mudassir" , age = 20 , department = "Ai")
print(thisdic)
print(thisdic["name"])
print(thisdic["department"])
print(thisdic["age"])

#this is 2nd method for accessing
print(thisdic.get("name"))

#getting keys
car = {
    "name" : "toyota" ,
    "model" : 2020 ,
    "length" : 45
}
print(car.keys())
car["color"] = "blue"
print(car.keys())


#getting values
car = {
    "name" : "toyota" ,
    "model" : 2020 ,
    "length" : 45
}
print(car.values())
car["color"] = "blue"
print(car.values())

#getting the items
car = {
    "name" : "toyota" ,
    "model" : 2020 ,
    "length" : 45
}
print(car.items())
car["color"] = "blue"
print(car.items())


#getting through loops
car = {
    "name" : "toyota" ,
    "model" : 2020 ,
    "length" : 45
}
if "model" in car:
    print("yes it is")

#updation of dictionary
dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
print(dic)
dic["name"] = "syed mudassir zaib"
print(dic)


dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
dic.update({"class" : "BS-AI-1D"})
print(dic)

#adding new items
dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
dic["color"] = ["red" , "mango" , "banana"]
print(dic)


dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
dic.update({"university": "superior"})
print(dic)


dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
dic.pop("class")
print(dic)


dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
dic.popitem()
print(dic)

dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
del dic["name"]
print(dic)

#Error ---- delete this dict
"""dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
del dic
print(dic)"""


dic = {
    "name" : "mudassir" , 
    "class" : "Ai",
    "progaram" : "Ai"
}
dic.clear()
print("Dict" , dic)


#looping in dictionary[key]

dic = {
    "name ": "mudassir" ,
    "class" : 12 ,
    "program" : "BS-AI"
}
for x in dic:
    print(x)
#2nd method
dic = {
    "name ": "mudassir" ,
    "class" : 12 ,
    "program" : "BS-AI"
}
for x in dic.keys():
    print(x)


#Now [values]
dic = {
    "name ": "mudassir" ,
    "class" : 12 ,
    "program" : "BS-AI"
}
for x in dic:
    print(dic[x])
#2nd method 
dic = {
    "name ": "mudassir" ,
    "class" : 12 ,
    "program" : "BS-AI"
}
for x in dic.values():
    print(x)

#we can retreive both
dic = {
  "name" : "mudassir" ,
  "program" : "Ai" ,
  "department" : "SE"
}
for x,y in dic.items():
	print(x,y)


#copying the dictionary
dic = {
  "name" : "mudassir" ,
  "program" : "Ai" ,
  "department" : "SE"
}
my_dic = dic.copy()
print(my_dic)


dic = {
  "name" : "mudassir" ,
  "program" : "Ai" ,
  "department" : "SE"
}
dic["name"] = "syed mudassirz zaib"
dic1 = dict(dic)
print(dic1)


#nested(3 dict inside 1) dictionary

family = {
     "child1" : {
          "name " : "mudassir",
          "age" : 20 ,
          "cast" : "syed "
     } ,
     "child2" : {
          "name" : "samad" ,
          "age " : 19 ,
          "cast" : "MIAn"
     },
     "child3" : {
          "name " : "muslim" ,
          "age " : 23 ,
          "cast" : "Syed1"
     }
}
print(family)




#now 3 dict in 1 (nested)
child1 = {
     "name" : "Miamonna" ,
     "age " : 17 ,
     "department" : "Ai"
}
child2 = {
     "name" : "suhal" ,
     "age ": 13 ,
     "department" : "CS"
}
child3 = {
     "name " : "aira",
     "age" : 11 ,
     "department" : "SE"
}

family_toghether = {
     "child1" : child1 ,
     "child2" : child2 ,
     "child3" : child3
}
print(family_toghether)
print(family_toghether["child1"]["name"])


#Loop through nested dictionary
my_family = {
     "child1" : {
          "name" : "mudassir" ,
          "age" : 23
     } ,
     "child2" : {
          "name" : "samad" ,
          "age" : 12
     } ,
     "child3" : {
          "name" : "muslim" ,
          "age" : 20
     }
}
for x , object in my_family.items():
     print(x)
     for y in object:
          print(y + " :" , object[y])

















