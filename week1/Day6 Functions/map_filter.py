#map
numbers=[1,2,3,4,5]
result=tuple(map(lambda x:x*x,numbers))
print(result)

#filter
numbers=[9,8,7,6,5]
res=list(filter(lambda x : x>7,numbers))
print(res)