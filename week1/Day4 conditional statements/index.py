#Formatted string

name='john'
age=21
print('hello',name)
print(f'my name is {name},im {age} years old')

user = {
    'name':'riya',
    'city':'calicut'
}

print(f"my name is {user["name"]} and i'm from {user["city"]}")

#Input()

users=input('Enter the user  name')
Age=input('enter the age ')
print(f'my name is {users} and my is age is {Age}')

bank_balance = 1000
deposit = int(input('Enter amount '))
total=bank_balance + deposit
print(total)