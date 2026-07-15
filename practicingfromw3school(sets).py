"""#Sets
#unordered
A = {"aslam" , "ahmad" , "akram" , "faiq", "daud"}
print(A)

#duplicate not allowed
B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor"}
print(B)

#in sets (True and 1) and (false and 0) treated as same
like = {"a" , "b" , True , 1 , False , 0} 
print(like)
 
like = {"a" , "b" , True , 1 , False , 0} 
print(len(like))

like = {"a" , "b" , True , 1 , False , 0} 
print(type(like))

#this is known as set constructor
like = set(("a" , "b" , True , 1 , False , 0))
print(like)


#accessing set items
A = {"aslam" , "ahmad" , "akram" , "faiq", "daud"}
for x in A:
    print(x)


A = {"aslam" , "ahmad" , "akram" , "faiq", "daud"}
print("aslam" in A)

A = {"aslam" , "ahmad" , "akram" , "faiq", "daud"}
print("aslam" not in A)


#adding method in set
A = {"aslam" , "ahmad" , "akram" , "faiq", "daud"}
A.add("mudassir")
print(A)

#update method adding 
A = {"aslam" , "ahmad" , "akram" , "faiq", "daud"}
B = {"aqsa" , "irum" , "jhool" , "gray"}
A.update(B)
print(A)

A = {"aslam" , "ahmad" , "akram" , "faiq", "daud"}
B = ["aqsa" , "irum" , "jhool" , "gray"]
C = ("huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor")
A.update(B , C)
print(A)


#remove set items
B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor"}
B.remove("shakoor")
print(B)

B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor"}
B.discard("daud")
print(B)

B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor"}
x = B.pop()
print(x)
print(B)


B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor"}
B.clear()
print(B)

B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor"}
del B
print(B)

#looping in sets
B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" , "huraira" , "shakoor"}
for z in B:
    print(z)

#joining sets
B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" }
A = {"mudassir" ,}
C = B.union(A)
print(C)

B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" }
A = {"mudassir" ,}
B.update(A)
print(C)

#union
B = {"huraira", "shakoor"  , "daud" , "horya" , "qaum" }
A = {"mudassir" ,}
C = A | B
print(C)

A = {"syed" , "mudassir" , "zaib"}
B = {1,2,3,4}
C = {"john" , "elia"}
D = {"A" , "B"  , "C"}
E = A.union(B , C , D )
print(E)

A = {"syed" , "mudassir" , "xaib"}
B = {"i"  , "am", "w3school"}
C = A.union(B)
print(C)

A = {"syed" , "mudassir" , "zaib"}
B = {1,2,3,4}
C = {"john" , "elia"}
D = {"A" , "B"  , "C"}
E = A | B | C | D
print(E)

#update means adding
a = {1,23,3}
b = {"a" , "B", "C"}
c = a.update(b)
print(a)


#intersection
A = {"syed" , "mudassir" , "zaib"}
B = {"syed", "mudassir" }
C = A.intersection(B)
print(C)

A = {"syed" , "mudassir" , "zaib"}
B = {1,2,3,4}
C = A & B
print(C)

A = {"syed" , "mudassir" , "zaib"}
C = {"john" , "elia"}
E = {"syed" , "horya" , "loop"}
F = A.intersection_update(C)
print(A)"""

 
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.intersection_update(set2)
print(set1)

set1 = {"apple", 1, "banana", 0, "cherry"}
set2 = {False, "google", "microsoft", "apple", True}
set3 = set1.intersection(set2)
print(set3)


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.difference(set2)

print(set3)


#we can also write this by like -= for difference_update
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 - set2

print(set3)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.difference_update(set2)

print(set1)


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.symmetric_difference(set2)

print(set3)


# ^  also use for symmetric_difference
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 ^ set2

print(set3)



set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.symmetric_difference_update(set2)

print(set1)


x = frozenset({"apple " , "banana" , "cherry"})
print(x)
print(type(x))












