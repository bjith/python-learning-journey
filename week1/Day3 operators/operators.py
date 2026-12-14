
#ARITHMETIC OPERATORS
a=20
b=10

print(a+b)#addition
print(a-b)#sbutraction
print(a*b)#multiplication
print(a/b)#division
print(a//b)#floor division
print(b%a)#modulus
print(a ** 2)#exponentiation

#ASSIGNMENT OPERATOR
x=10
x+=20
x-=5
x*=2
x/=2
print(x)

#COMPARISON OPERATOR
print(10==10)
print(10=='10')
print(10!=20)
print(10<20)
print(1>2)
print(10>5<10)#TRUE print(1(10>5)<10)

#LOGICAL OPERATOR
print(10<3 and 30>20)
print(10<2 or 2>1)
print(not 10!=10)

#IDENTITY OPERATOR
#is
a=[1,2,3]
b=[1,2,3]
print(a==b) #TRUE
print(a is b) #FALSE - bcoz a and b shares different memory space

c=[9,0,8]
d=c
print(c==d)
print(c is d)

c=[9,0,8]
d=c
d.append(4)
print(c==d) #True - whenever changes value of d ,it automatically changes value of c also
print(c is d) #True

#is not
c=[9,0,8]
d=c
d.append(4)
print(c==d) #True 
print(c is not d) #False

#MEMBERSHIP OPERATOR
fruits=['apple','mango','banana']
print('Apple' in fruits)
print('apple' in fruits)
print('Apple' not in fruits)