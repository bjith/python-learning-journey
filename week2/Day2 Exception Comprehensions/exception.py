#try except else finally
# try:
#     number=int(input('Enter a number '))
#     result=100/number
# except ZeroDivisionError :
#     print('The number cant be divisible  by zero')
# except ValueError :
#     print('Enter a valid number')
# else:
#     print(f'There is no error and the result is {result}')
# finally:
#     print('Iam always running.....')
#     print('Execution finished.....')
    
# #
# try:
#     age = int(input('Enter your age: '))
# except ValueError:
#     print('Enter a valid number')
# else:
#     print(f'There is no error and the age is {age}')
# finally:
#     print('Iam always running.....')
#     print('Execution finished.....')
    
#raise - should mention error
# age=int(input('Enter you age '))
# if age <= 0 :
#     raise ValueError('Enter a valid age ')

# age=18
# if age < 18:
#     raise ValueError('You must be 18 or older')
# print('Access granted')

##
# def amount(amt):
#     if amt <=0:
#         raise ValueError('Enter a valid amount')
#     print('Amount withdrawal successfully')
# amount(-27890)

##
try:
    age=10
    if age < 18 :
        raise ValueError('Your age must be 18 or older')
    print('access granted')
except ValueError as error:
    print('error founded:',error)