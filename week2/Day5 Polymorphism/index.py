##Method overriding
# class Animal:
#     def sound(self):
#         print("Animal makes sound")
# class Dog(Animal):
#     def sound(self):
#         print('Dog barks')
# d=Dog()
# d.sound()

##operator overloading

# class Book:
#     def __init__(self,pages):
#         self.pages=pages
#     def __add__(self,other):
#         print(self.pages + other.pages)
        
# b1=Book(300)
# b2=Book(200)
# b1+b2

##Method Overloading
#using default arguments
class Calculator:
    def add(self,a,b,c=0):
        return a + b+c
c1=Calculator()

print(c1.add(10,30))
#using arbitary arguments
class Calculator:
    def add(self,a,b,c=0,*args):
        total = 0
        for item in args:
            total += item
        return total + a + b + c
c1=Calculator()
print(c1.add(10,30,20,30,50,60,90))
