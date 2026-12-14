#ACTIVITY 1

#1
list =[10,20,30]
list.append(40)
list.append("python")
print(list)

#2
insert=[10,20,30,40]
insert.insert(0,100)
insert.insert(2,500)
print(insert)

#3
li1=[1,2,3]
li2=[4,5,6]
li1.extend(li2)
print(li1)

#4
remove=[10, 20, 30, 20, 40, 20]
remove.remove(20)
#remove.remove(100)
print(remove)

#5
pop=[100, 200, 300, 400, 500]
pop.pop()
pop.pop(1)
print(pop)

#6
students=['student1','student2','student3','student4','student5']
students.clear()
print(students)

#7
sort=[45, 12, 89, 23, 67, 5]
sort.sort()
print(sort)
sort.sort(reverse=True)
print(sort)

#8
reverse=[1,2,3,4,5,6,7,8,9,10]
reverse.reverse()
print(reverse)

#9
count=[10, 20, 10, 30, 10, 40, 20]
x=count.count(10)
print(x)
y=count.count(20)
print(y)

#----------------------------------------------------------------------------

#ACTIVITY 2

#10
numbers = [10, 20, 30, 40, 50, 60, 70, 80] 
print(numbers[:4])
print(numbers[2:6])
print(numbers[4:])
print(numbers[0:9])
#11
z=numbers[1::2]
print(z)
print(numbers[2::3])
numbers1 = [10, 20, 30, 40, 50, 60, 70, 80] 
numbers1.reverse()
print(numbers1)
print(numbers[1::2])

#11
names = ["John", "David", "Alex", "Peter", "Rahul", "Sam"] 
print(names[-1])
print(names[-3:])
print(names[:-1])
print(names[-5:-1])

#ACTIVITY 3

#13
number = [45, 12, 89, 23, 67, 5, 100] 
print(len(number))
print(max(number))
print(min(number))
print(sum(number))
print(sorted(number))

#14
marks=[20,30,40,44,21]
print(max(marks))
print(min(marks))
total=sum(marks)
print(total)
print(total/len(marks))
print(sorted(marks))

#ACTIVITY 4

#15
setz={10, 20, 30, 10, 20, 40, 50, 30} 
print(setz)
print(len(setz))
#print(set[2])

#16
set2={10, 20, 30}
set2.add(40)
set2.add(50)
print(set2)

#17
lista = [10, 20, 30, 40, 50]
listb = [30, 40, 50, 60, 70] 
seta=set(lista)
setb=set(listb)
print(seta)
print(setb)
inter=seta.intersection(setb)
union_data=seta.union(setb)
print(inter)
print(union_data)

#ACTIVITY 5

#18
tuple= (10, 20, 30, 20, 40, 20, 50) 
print(tuple)
print(tuple.count(20))
print(tuple.count(10))
print(tuple.count(100))

#19
fruits = ("apple", "banana", "orange", "mango", "banana") 
print(fruits.index('apple'))
print(fruits.index('banana'))
print(fruits.index('mango'))
#print(fruits.index('grape'))

#ACIVITY 6

#20
num = [10, 20, 10, 30, 20, 40, 30, 50] 
conv=set(num)
print(conv)

#21
shopping=['soap',"fruits","vegetables","snacks","sweets"]
shopping.append("detergent")
print(shopping)
shopping.insert(0,'glasses')
print(shopping)
shopping.remove('glasses')
print(shopping)
print(len(shopping))

#22
mark = [45, 78, 90, 56, 78, 89, 35, 90, 67] 
print(max(mark))
print(min(mark))
occurence=mark.count(90)
print(occurence)
mark.sort(reverse=True)
print(mark)
print(mark[0:3])
dup=set(mark)
print(dup)

#23
employees=['arun','ajmal','adarsh','binoy','bijoy','jinoy','sijoy','jijoy','vinoy','sunoy']
print(employees[0:5])
print(employees[7:])
employees.append('shinoy')
print(employees)
employees.remove('shinoy')
print(employees)
employees.reverse()
print(employees)
print(len(employees))