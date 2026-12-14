#For loop
fruits = ['apple','banana','orange','kiwi']
for item in fruits:
    print(item)

course='python'
for item in course:
    if item=='t':
        print('yes')
    else:
        print('no')
    
#range(start:end:step)
for i in range(5):
    print(i)
    
for i in range(2,10,2):
    print(i)
    
#reverse using negative indexing
for i in range(10,1,-1):
    print(i)
    
#convert range() into list
number=range(0,11)
print(list(number))

#element access using range
fruit=['apple','banana','kiwi']
for i in range(len(fruit)-1,-1,-1):
    print(fruit[i])
    
word='python'
for i in range(len(word)-1,-1,-1):
    print(word[i])
    
#While loop
i=0
while i<=7:
    print(i)
    i+=1
    
#Loop control statements
#break
for i in range(5):
    print(i)
    if i==3:
        break
    
#continue
for i in range(6):
    if i ==3:
        continue
    print(i)
    
#pass - does nothing,acts as a placeholder
for i in range(8):
    pass

#NESTED LOOP
for i in range(1,6):
    for j in range(6,11):
        print(i,j)
        
#Pattern priniting
for i in range(5):
    for j in range(5):
        print('*',end='')
    print()