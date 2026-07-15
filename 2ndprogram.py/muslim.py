"""def changecase(func):
    def myinner():
        return func().upper()
    return myinner()
@changecase
def my_function():
    return "hello Muslim"
print(my_function)

def changecase(mus):
    def myinner():
        return mus().lower()
    return myinner()
@changecase
def my_function():
    return "HELLO MUDASSIR"
print(my_function)"""

#Fibonacci Sequence Generator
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

def gen():
  try:
      yield 1
      yield 2
      yield 3
  finally:
      print("finally completed")
new = gen()
print(next(new))
print(next(new))
print(next(new))
new.close()




def z():
  try:
     yield "syed"
     yield "mudassir"
     yield "zaib"
  finally:
     print("finally completed")
nawe = z()
print(next(nawe))
print(next(nawe))
print(next(nawe))
nawe.close()

