#LEVEL 1
#1
name='john'
age=21
city='calicut'
print(f'Hello {name}')
print(f'You are {age} years old')
print(f'You are from {city}')

#2
x=int(input('Enter the first number '))
y=int(input('Enter the second number '))
print(f'The added result will be {x+y}')
print(f'The sbutracted result will be {x-y}')
print(f'The divided result will be {x/y}')
print(f'The multiplied result will be {x*y}')
print(f'The modulus result will be {x%y}')

#3
num = int(input('Enter the number '))
if (num%2 == 0):
    print(f'{num} is an even number')
else:
    print(f'{num} is an odd number')    
    
#4
number = int(input('Enter a number ')) 
if (number>0):
    print(f'{number} is positive')   
elif (number<0):
    print(f'{number} is negative')   
else :
    print(f'Given number is zero')        
    
#5
Age = int(input('Enter your Age '))
if Age >= 18:
    print('you can vote')
else:
    print('you cant vote') 

#6
a=int(input('Enter first number '))
b=int(input('Enter second number '))
if (a>b):
    print(f'{a} is greater than {b}')
elif (a<b):
    print(f'{a} is less than {b}')
else :
    print(f'both a nd b are same')   
    
#7
mark = int(input('Enter your mark '))
if mark >=40:
    print('Passed')
else:
    print('Failed')
    
#LEVEL 2
#8
num1=int(input('Enter first number '))
num2=int(input('Enter second number '))
num3=int(input('Enter Third number '))
if num1>num2 and num1>num3:
    print(f'{num1} is greater')
elif num2>num1 and num2>num3:
    print(f'{num2} is greater')
else:
    print(f'{num3} is greater')

#9
Mark = int(input('Enter your mark '))
if Mark <0 or Mark >100:
    print("The entered value is invalid")     
elif Mark > 90 :
    print('A+')
elif Mark > 80 :
    print('A')
elif Mark > 70 :
    print('B')         
elif Mark > 60 :
    print('C') 
elif Mark > 50 :
    print('D')  
else:
    print('failed')        
    
#10     
customer = input('Enter customer name ')
units = int(input('Enter the units consumed '))
if units <=100:
    print(f'The total bill is {2*units} INR')
elif units <=200:
    print(f'The total bill is {3*units} INR')
elif units <=300:
    print(f'The total bill is {5*units} INR')
else:
    print(f'The total bill is {7*units} INR')         
    
#11
username = input('Enter the user name ')
password = input('Enter the password ')
if username=='admin' and password=='python123':
    print('Login successful')
else:
    print('Inavlid username or password')
    
#12
divi = int(input('Enter the number '))
if( divi%3==0 and divi%5==0 ):
    print(f'{divi} can be divided by both 3 and 5')
elif(divi%3==0):
    print(f'{divi} can be only divided by 3')
elif(divi%5==0):
    print(f'{divi} can be only divided by 5')
else:
    print('Cannot be divided by both 3 and 5')

#13
balance = int(input('Enter you current A/C balance '))
withdrawal = int(input('Enter the amount you needed to withdraw '))
if withdrawal <=0:
    print('Invalid amount')
elif withdrawal > balance:
    print('Insufficient bank balance')
else:
    print('Operation succesful')
    
#14
corner1=int(input('Enter the first angle '))
corner2=int(input('Enter the second angle '))
corner3=int(input('Enter the third angle '))
if (corner1+corner2+corner3 !=180) or (corner1<0 or corner2 <0 or corner3 <0):
    print("The values are incorrect")
elif corner1==corner2==corner3:
    print('Its an equilateral triangle')
elif corner1==corner2 or corner1==corner3 or corner2==corner3:
    print('Its an Isosceles triangle')
else:
    print('Its scalene')