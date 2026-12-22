##Method overriding
class Animal:
    def sound(self):
        print("Animal makes sound")
class Dog(Animal):
    def sound(self):
        print('Dog barks')
d=Dog()
d.sound()

##operator overloading

class Book:
    def __init__(self,pages):
        self.pages=pages
    def __add__(self,other):
        print(self.pages + other.pages)
        
b1=Book(300)
b2=Book(200)
b1+b2