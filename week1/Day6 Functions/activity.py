#1
for i in range(1,11):
    print(i)
    
#2
n=10
while n>0:
    print(n)
    n-=1
    
#3
for i in range(2,51,2):
    print(i)
    
#4
total=0
for i in range(101):
    total=total+i
print('sum=',total)

#5
given = 'fruits'
for i in range(len(given)):
    print(given[i])
    
#6
num=int(input('Enter a number '))
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
print(factorial)

#7
num=int(input('Enter a number '))
for i in range(11):
    print(i*num)
    
#8
letter = input('Enter a string ')
count=0
for item in letter:
    if item.lower() in 'aeiou' :
        count+=1
print(count)

#9
for i in range(21):
    if i%3==0:
        continue
    print(i)

#10
i=0
for i in range(21):
    if i==11:
        break
    print(i)
    
#11
a=int(input('Enter the first number '))
b=int(input('Enter the first number '))
def largest(a,b):
    if a>b:
        print('a is greater')
    else:
        print('b is greater')
largest(a,b)

#12
pattern=[1,2,1,2,3]
for i in pattern:
    print('*'*i)
    
    
