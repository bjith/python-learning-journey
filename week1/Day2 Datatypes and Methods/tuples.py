my_tuple = (1,2,3,4,5,20,20)
mixed=(1,2,3,'hello')
single =(1,)#if no ',' then it will be int
nested=(1,(2,3),4,5) 
print(my_tuple)
print(mixed)
print(single)
print(nested)
print(type(single))

#negative indexing
print(my_tuple[-1])

#positive indexing
print(my_tuple[3])

#----------------------------------------------------

#TUPLE METHODS

#count
print(my_tuple.count(20))

#index(item)-find the first index of an element
print(my_tuple.index(20))
