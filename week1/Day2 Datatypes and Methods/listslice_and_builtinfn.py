#LISTSLICE(start:end(excludes):step)-return a portion from a list
number=[10,20,30,40,50,60]
print(number[0:2])
print(number[:4])#returns first 4 elements
print(number[4:])#returns last elements after first 4 elements
print(number[::2])#skips 1 value in b/w
print(number[::3])#skips 2 value in b/w

#NEGATIVE INDEXING
print(number[-4:])
print(number[-4:-2])

#BUILT-IN FUNCTIONS
numbers=[1,2,3,4,5,6,7,8,30]
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))
print(len(numbers))