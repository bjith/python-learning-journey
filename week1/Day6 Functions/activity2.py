#Activity 1: Simple Greeting
def greet(name):
    print( f'Hello {name}')
greet(name='Arun')

#Activity 2: Personal Information
def student_details(name,age,course):
    print(f'Hello my name is {name},im {age} years old,iam studying {course} ')
student_details('arun',21,'python')

#Activity 3: Addition of Two Numbers
def add(a,b):
    print (a+b)
add(10,20)

#Activity 4: Basic Calculator
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b
print('Addition:',add(10,20))
print('Subtraction:',sub(10,5))
print('Multiplication:',multiply(10,20))
print('Division:',divide(10,5))

#Activity 5: Area of a Rectangle
def rectangle_area(length,width):
    area=length*width
    return area
print(rectangle_area(10,5))

#Activity 6: Default Arguments
def student(name,course='python'):
    print(f'My name is {name},Im studying {course}')
student('rahul')

#Activity 7: Keyword Arguments
def employee(name,age,salary):
    print(f'Im {age} years old,I got a salary of {salary} rupees and My name is {name}')
employee(name='ajin',age=30,salary=500000)

#Activity 8: Variable-Length Arguments
def salary(*args):
    print(args)
    print(sum(args))
salary(10000,20000,30000,40000)

#Activity 9: Variable-Length Keyword Arguments
def employee_details(**details):
    print(details)
employee_details(
    name='kuttan',
    age=30,
    salary=40000,
    location='calicut'
)

#Activity 10: Multiple Return Values
def calc(a,b):
    addition=a+b
    subtraction=a-b
    muliplication=a*b
    division=a/b
    return addition,subtraction,muliplication,division
addition,subtraction,muliplication,division=calc(10,2)
print(addition)
print(subtraction)
print(muliplication)
print(division)

#Activity 11: String Function
def process_name(name):
    upper=name.upper()
    lower=name.lower() 
    length=len(name)
    reverse=name[::-1]
    print(upper,lower,length,reverse)
process_name('string')

#Activity 12: Lambda Function
add=lambda x,y : x+y
print(add(10,5))

square=lambda x : x**2
print(square(10))

cube=lambda x : x**3
print(cube(10))

multi=lambda x,y : x*y
print(multiply(2,4))

#Activity 13: Function with User Input
num1=int(input('Enter first number '))
num2=int(input('Enter second number '))
def add(num1,num2):
    return num1+num2
print(add(num1,num2))

#Activity 14: Student Marks Calculator
def marks(python,django,react):
    total=python+django+react
    avg=total/3
    return total,avg
total,avg=marks(40,30,80)
print(total)
print(avg)