#Function
def greet():
    print('Hello world')
greet()
#print(greet()) - Its returns none

def greet():
    return 'Hello'
print(greet())

def addition():
    a=10
    b=20
    print(a+b)
addition()

def addition(a,b):
    print(a+b)
addition(60,70)

#Types of function Arguments
#Positional arguments
def addition(a,b):
    print(a+b)
addition(30,70)

#Keyword arguments
def user(name,age):
    print(name,age)
user(name='Arun',age=30)

#Default arguments
def greet(name='guest'):
    print(f'hello,{name}')
greet() #hello guest
greet('John') #hello john

#default arguments should be comes only after positional argument whille defining

#Arbitrary positioonal arguments
def numbers(a,*args):
    print(a)
    print(args)
numbers(1,2,3,4)

#Arbitrary keyword argument
def student_dt(**kwargs):
    print(kwargs)
    print(kwargs['name'])
    
student_dt(
    name='Arun',
    age=21,
    course='python'
)

def addition(a,b):
    return a+b
total=addition(10,20)
print(total)
final=total*2
print(final)

def calculation(a,b):
    addition=a+b
    multiply=a*b
    div=a/b
    return addition,multiply,div
a,b,c=calculation(10,5) #unpacking
print(a)
print(b)
print(c)

#Lambda function
add = lambda x,b:x+b
print(add(10,5))

square=lambda x,b:x**b
print(square(10,2))

#Gnerator function
def function():
    yield 0
    yield 1
    yield 3
    yield 4
    yield 5
result=function()
print(next(result))
print(next(result))
print(next(result))
print(next(result))
print(next(result))

def generator():
    for i in range(6):
        yield i
num=generator()
for number in generator():
    print(number)
    
#Iterable
numbers=[1,2,3,4,5]

my_iterable=iter(numbers)
print(next(my_iterable))
print(next(my_iterable))
print(next(my_iterable))
print(next(my_iterable))
print(next(my_iterable))

#Decorators function

def decorator(greet):
    def wrapper():
        print('before')
        greet()
        print('after')
    return wrapper

@decorator
def greet():
    print('hello')
greet()

