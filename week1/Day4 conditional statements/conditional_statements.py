#if

# if True:
#     print('yes')

# if not True:
#     print('yes')
    
# if not (8>2) :
#     print('greater')    
    
# if []:
#     print(yess)   #[] returns false
    
#if-else
# age = 21
# if age >= 18:
#     print('you can vote')
# else:
#     print('you cant vote')        
    
#elif

# mark = int(input('Enter your mark '))    
# if mark > 90:
#     print('A')
# elif mark > 80:
#     print('B')
# elif mark > 70:
#     print('c')         
# elif mark > 50:
#     print('d')  
# else:
#     print('failed')        

#Nested if statement

username=input('Enter user name ')
password = input('Enter pass ')
if username=='admin':
    if password == '1234':
        print('login successful')
    else:
        print('password incorrect')
else:
    print('Inavlid username')