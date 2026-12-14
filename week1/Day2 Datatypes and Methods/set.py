my_set={1,2,3,3,33}
print(type(my_set))
mixed={1,2,'hello'}

#SET METHODS

#add(item)-add item 
numbers={1,2,3,4,True,'hello'}#1 doesnt appears in o/p bcz True and 1 is same 
print(numbers)
numbers.add(20)
print(numbers)

#update([])-add multiple values
numbers.update([20,30,60])
print(numbers)

#remove(item)-remove an item (key error => if not found the item)
numbers.remove('hello')
print(numbers)

#discard(item)-remove an item (does not return error if item not found)
numbers.discard(100)
print(numbers)

#clear()
numbers.clear()
print(numbers)

#union()-combine all elements from two sets
numbers1={1,2,3,4}
numbers2={4,5,2,3,6,7,8}
x=numbers1.union(numbers2)
print(x)

#intersection()-common elements
y=numbers1.intersection(numbers2)
print(y)

