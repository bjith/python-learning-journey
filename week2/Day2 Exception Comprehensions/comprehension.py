numbers = [1,2,3,4]
addition=[]
for num in numbers:
    addition.append(num+2)
print(addition)

#comprehension
#list[expression Loop]
number=[9,8,7,6,2,4,7]
result=[item*item for item in number]
print(result)

##list comprehension with condition
number=[9,8,7,6,2,4,7]
result=[item for item in number if item%2==0] #if item%2==1 - odd numbers
print('even number:',result)#even numbers

#list comprehension with if else condition
num=[1,2,3,4,5,6,7,8,9]
res=['even' if item%2==0 else 'odd' for item in num]
print(res)

##
a=10
b=5
temp=a
a=b
b=temp

print(a)
print(b)

##Nested list
product=['apple','banana','kiwi']
price=[100,200,300]
result=[(num,i) for num in product for i in price]
print(result)

##dictionary
nu=[1,2,3,4,5]
dict={num:num*2 for num in nu}
print(dict)

prices=[2321,34554,46653,654,5463,345,2343]
sett={pri for pri in prices if pri>5000}
print(sett)
