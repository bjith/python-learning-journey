#parent class / base class / super class
#child class / sub class / derived class

##Types of Inheritance

#1.Single Inheritance - single parent and child classes
class Parent:
    def speak(self):
        print('Parent can Speak')
class Child(Parent):
    pass

child1=Child()
child1.speak()

#2.Multiple Inheritance - multiple parent and 1 child
class Father:
    def skill1(self):
        print("Father can drive")
class Mother:
    def skill2(self):
        print('Mother can sing')
class Child(Father,Mother):
    pass

c=Child()
c.skill1()
c.skill2()

#3.Multilevel Inheritance-parent inherits from grandparent then child inherits from the parent
class Grandparent:
    def house(self):
        print('Grandparent have house')
class Parent(Grandparent):
    def car(self):
        print('Parent has a car')
class Child(Parent):
    pass

obj=Child()
obj.car()
obj.house()

#4.Hierarchical Inheritance-single parent multiple child
class Animal:
    def walk(self):
        print('Animal can walk')
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

class Cat(Animal):
    pass
dog=Dog()
cat=Cat()
dog.walk()


##Super()
# class Parent:
#     def __init__(self):
#         print('Parent class')
#     def greet(self):
#         print('Hello')
# class Child(Parent):
#     def __init__(self):
#         super().__init__()
#         super().greet()
#         print('Child class')
# c=Child()
##
class Parent:
    def __init__(self):
        print('Parent class')
    def greet(self,name):
        self.name=name
        print(f'Hello {name}')
class Child(Parent):
    def __init__(self,name):
        super().__init__()
        super().greet(name)
        print('Child class')
c=Child('John')