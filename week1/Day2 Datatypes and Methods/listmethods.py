#LIST METHODS

#Append(item)-Add elements to the last
numbers = [1,2,3]
numbers.append(4)
numbers.append([3,'hello'])
print(numbers)

#INSERT(index,element)-Add element to specified index
insert = [1,2,3]
insert.insert(0,20)
insert.insert(10,22)
insert.insert(4,28)
print(insert)

#EXTEND(iterable)-Add multiple elements 
number=[1,2,3]
number.extend([4,5,6])
print(number)

#REMOVE(item)-Remove first occurence
remove=[1,2,3,4,5,3]
remove.remove(3)
print(remove)

#POP(index)-Remove and return specific element 
pop=[1,2,3]
x=pop.pop(1)
print(pop)
print(x)

#CLEAR()-Remove all elements
clear=[1,2,3]
clear.clear()
print(clear)

#SORT()-Sort elements
sort=[3,6,19,80,56,78]
sort1=[33,62,1339,803,526,78]
sort.sort()#by default ascending order
sort1.sort(reverse=True)#Descending order
print(sort)
print(sort1)

#REVERSE()-reverse order
reverse=[1,2,3,4,5,6,7,8,9]
reverse.reverse()
print(reverse)

#COUNT(item)-count the occurence of an element
count=[10,20,30,10,201,10]
x=count.count(10)
print(x)

#----------------------------------------------------------------------------------------------------#

#LEN()-buit in fn to get the length
length=[1,2,3,4,5]
print(len(length))