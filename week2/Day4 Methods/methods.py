##Types of methods
#instance method - works with instance attribute
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age=age
    def greet(self):
        print(f'Hello {self.name}')
s1=Student('John',43)
s1.greet()

#class method - works with class attribute
class Student:
    schoolName='ABC School'
    
    @classmethod #decorator
    def changename(cls):
        cls.schoolName="XYZ School"
        print(f'SchoolName : {cls.schoolName}')
        
s1=Student()
s1.changename()

#static method - doessnt need cls and self
class Calculator:
    @staticmethod #decorator
    
    def add(a,b):
        return a + b
c=Calculator()
print(c.add(50,50))