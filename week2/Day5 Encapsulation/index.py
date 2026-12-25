#Access modifiers
# 1. Public attributes
class Student:
    def __init__(self):
        self.name='John' 
        print(f'My name is {self.name}')
s=Student()
print(s.name)

# 2. Protected Attributes
class Student:
    def __init__(self):
        self._name='John' # '_name' indicates protected attributes
        
        print(f'My name is {self._name}')
s=Student()
print(s._name)

# 3. Private Attributes
class Student:
    def __init__(self):
        self.__name='John' #'__name' indicates private attribute
        print(f'My name is {self.__name}')
s=Student()
#print(s.__name) # Attribute error bcoz cant access a private attribute outside that class

##Updating values using getters and setters in private attributes

class Student:
    def __init__(self):
        self.__salary=30000
    #getter
    def get_salary(self):
        return self.__salary
    #setter
    def set_salary(self,value):
         self.__salary=value
         
s1=Student()
print(s1.get_salary()) #30000
s1.set_salary(50000)
print(s1.get_salary()) #50000