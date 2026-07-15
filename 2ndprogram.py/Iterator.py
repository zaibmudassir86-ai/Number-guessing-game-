#iterator wo cheez hota hai jo data ko aik aik karke return kardeta hai 
#sab data aik sath nahi deta , jab tum bolo tab next value deti hai
numbers = [0,1,2,3,4,5]
it = iter(numbers)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))


string = "banana"
it = iter(string)

print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))