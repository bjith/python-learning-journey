
class Student:
    #attributes
    name='John'
    age=30
    #methods
    def greet(self):
        print('Hello World')

#calling attributes    
obj=Student()
print(obj.name)
print(obj.age)
#calling methods
obj.greet()

class Employee:
    def greet(self,name): #self refers to the current object
        print(f'Hello { name }')
emp1=Employee()
emp1.greet('John')
emp2=Employee()
emp2.greet('Anil')

class Car:
    def carfunc(self, model,make):
        print(f'My car is {model} and it is manufactured by {make}')
car1=Car()
car1.carfunc('Ford','EcoSport')

## Constructor Method
class Car:
    def __init__(self):
        print('Constructor method')
obj=Car() # print fn executes automatically whenever the class is called 

##
class Car():
    def __init__(self,make,made):
        self.make=make
        self.made=made
        print(f'My car is {make} {self.made}')
car1=Car('Toyota','Liva')

##combing mutliple methods
class Car():
    def __init__(self,make,model):
        self.make=make
        self.model=model
    def drive(self):
        print(f'Im driving {self.make} {self.model}')
        
car1=Car('ford','figo')
car1.drive()

##
class Car():
    def __init__(self,make,model):
        self.make=make
        self.made=model
    def drive(self,name):
        print(f'{name} driving {self.make} {self.made}')
            
car1=Car('ford','figo')
car1.drive('John')