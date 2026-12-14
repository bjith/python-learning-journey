#Section 1: Built-in Functions

##1. Student Marks Analyzer
# stu_mark=[]
# for i in range(1,6):
#     marks=int(input(f'Enter marks of sub{i} '))
#     stu_mark.append(marks)
# total=sum(stu_mark)
# avg=total/len(stu_mark)
# max_v=max(stu_mark)
# min_v=min(stu_mark)
# print('total:',total)
# print('avg:',avg)
# print('max_v:',max_v)
# print('min_v:',min_v)

##2. Employee Name Processing
# employee_data=[]
# for i in range(1,6):
#     employees=input(f'Enter employee name of {i}: ')
#     employee_data.append(employees)
# total=len(employee_data)
# print(employee_data)
# print('Total employees',total)
# sort=sorted(employee_data)
# print('sorted data',sort)

##3 word reversing without using reverse indexing
# word='hello'
# result=''
# for i in range(len(word)-1,-1,-1):
#     result+=word[i]
# print(result)

##3. Product Price Calculator
# price_data=[]
# total=0
# for i in range(1,5):
#     price=int(input(f'Enter price of product{i} '))
#     price_data.append(price)
# total=sum(price_data)
# print(total)

##4. Number Processing
# number=int(input('Enter a negative number '))
# if number < 0 :
#     
#     print('Absolute value : ',abs(num))
# else:
#     print('The number is not a negative number')

##Section 2: User-defined Functions
##5. Electricity Bill Calculator
# def hundred():
#     print(f'The charge for {units} units is {units*2}')
# def twohundred():
#     print(f'The charge for {units} units is {units*3}')
# def morethan():
#     print(f'The charge for {units} units is {units*5}')
    
# units=int(input('Enter units consumed : '))
# if units <= 100:
#     hundred()
# elif units <= 200:
#     twohundred()
# elif units>201:
#     morethan()
# else:
#     print('Enter a valid unit')
    
##6. Palindrome Checker
# pali=input('Enter a word: ')
# def palindrome(pali):
#     if pali == pali[::-1]:
#         print(f'{pali} is a palindrome')
#     else:
#         print(f'{pali} is not a palindrome')
# palindrome(pali)

##7. ATM Withdrawal System
# balance=10000
# def check_balance():
#     global balance
#     print(f'Your balance is {balance}')
# def deposit():
#     global balance
#     depo=int(input('Enter your deposit amount '))
#     balance+=depo
#     print(f'Your balance is {balance}')
#     print('Amount deposited successfully')
# def withdraw():
#     global balance
#     draw=int(input('Enter your withdrawal amt '))
#     balance-=draw
#     print(f'Your balance is {balance}')
#     print('Amount deposited successfully')
    
# while True:
#     print('=== SELECT A CHOICE ===')
#     print('1.Check bank balance')
#     print('2.Deposit amount')
#     print('3.Withdraw amount')
#     print('4.Exit')
#     choice=input('Select your choice  : ')
#     def atm(choice):
#         if choice == "1":
#             check_balance()
#         elif choice == "2":
#             deposit()
#         elif choice == '3':
#             withdraw()
#         elif choice == '4':
#             print('Thank you for using the ATM')
#             return False
#         else:
#             print('Invalid choice input')
#     if atm(choice)==False:
#         break

##8. Student Grade Calculator
# grade=int(input('Enter mark of subject '))
# def grade_data(grade):
#     if grade >100:
#         print('Enter a valid mark')
#     elif grade >=90:
#         print('Grade : A+')
#     elif grade >=80:
#         print('Grade : A')
#     elif grade >=70:
#          print('Grade : B')
#     elif grade >=60:
#         print('Grade : C')
#     else:
#          print('Grade : Fail')
# grade_data(grade)

##9. Password Strength Checker
# password=input('Enter your password : ')

# def passchecker(password):
#     if len(password)<8:
#         return 'Password should be a minimum of 8 characters'
#     elif not any(char.isupper() for char in password):
#         return 'Password should have atleast one uppercase'
#     elif not any(char.isdigit() for char in password):
#         return 'Password should have atleast one digit'
#     elif not any(not char.isalnum() for char in password):
#         return 'Password should have atleast one special charcater'
#     else:
#         return 'Password created successfully'
# result=passchecker(password)
# print(result)

##10. Shopping Discount Calculator
# discount=0
# def five():
#     global discount,price
#     discount=price * 20/100
#     price+=discount
#     print(f'your total is {price} ')
# def three():
#     global discount,price
#     discount=price * 10/100
#     price+=discount
#     print(f'your total is {price} ')
# price=int(input('Enter your price : '))
# def discount_calc(price):
#     if price > 5000:
#         five()
#     elif price > 3000:
#         three()
#     else:
#         print(f'Your total is {price}')
# discount_calc(price)

##SECTION 3
##11. Salary Increment
# sal=[]
# for i in range(1,6):
#     salary=int(input('Employee salary '))
#     sal.append(salary)
# sal_incr=lambda x : x + (x * 10/100)
# result=list(map(sal_incr,sal))
# print(result)

##12. Filter Eligible Students
# marksList=[]
# for i in range(1,6):
#     marks=int(input('Enter your marks '))
#     marksList.append(marks)
# result=list(filter(lambda x : x >= 50 ,marksList))
# print(result)

##13. Product Price Sorting
# products=[]
# for i in range(1,4):
#     name=input('Enter product name ')
#     price=int(input('Enter product price '))
#     products.append((name,price))
# result=sorted(products,key=lambda x : x[1])
# print(result)

##14. Find Long Names
# Name=[]
# for i in range(1,5):
#     name=input('Enter name ')
#     Name.append(name)
# result=list(filter(lambda x : len(x)>=5,Name))
# print(result)

##Section 4: Generator Functions
##15. Generate Invoice Numbers
# def invoice_generator():
#     for i in range(10000,10011):
#         yield i
# for number in invoice_generator():
#     print(number)

##16. Generate Even Numbers
# limit=int(input('Enter the limit '))
# def even_generator():
#     for i in range(limit+1):
#         if i%2==0:
#             yield i
# for num in even_generator():
#     print(num)

##17. Fibonacci Generator
# count=int(input('Enter your count '))
# num=0
# def fibio_generator():
#     for i in range(count):
#         global num
#         num+=i
#         yield num
# for fibi in fibio_generator():
#     print(fibi)

##18. Generate Multiplication Table
# number = int(input('Enter number '))
# num=0
# def multiplication_generator():
#     for i in range(11):
#         global num
#         num= i*number
#         yield num
# for mul in multiplication_generator():
#     print(f'{mul}*{number}={num}')

##19. Transaction History Generator
# history=[]
# def transaction_history():
#     for i in range(5):
#         transaction=int(input('Enter the transaction amounts '))
#         history.append(transaction)
#         yield transaction
#print(history)
# for trans in transaction_history():
#     print(f'transaction:{trans}')
    
##Section 5: Decorator Functions
##20. Login Activity Logger
def decorator(login):
    def wrapper():
        print('Checking login details.....')
        login()
    return wrapper
    
@decorator
def login():
    print('User logged in succesfully!')
login()