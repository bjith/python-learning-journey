#Local scope
def student():
    name='John' #Local variable
    print(name)
# print(name) #Name error
student()

#Global scope
name='arjun' #Global variable
def student():
    print(name)
print(name)
student()

#global keyword

count=0
def counter():
    global count #globalkeyword used to update the variable inside a fn
    count=+20
    print(count) #20
print(count) #0
counter()
print(count) #20

#ATM 
balance=10000

def check_balance():
    global balance
    print(f"Your balance is {balance}")
def amt_depo():
    global balance
    depo=int(input("Enter your depo amt "))
    balance+=depo
    print(f"your balance is {balance}")
def amt_withdraw():
    global balance
    withdraw=int(input('Enter you withdraw amt '))
    balance-=withdraw
    print(f"your balance is {balance}")
        
while True:
    print("====Select Choice====")
    print("1.Check bank balance")
    print("2.Amount deposit")
    print("3.Amount withdrawal")
    print("4.exit")
    
    choice=input('Enter Your choice ')
    if choice == "1":
        check_balance()
    elif choice =="2":
        amt_depo()
    elif choice == "3":
        amt_withdraw()
    elif choice == "4":
        print('Thank you for using this ATM')
        break
    else:
        print('Enter a valid choice')