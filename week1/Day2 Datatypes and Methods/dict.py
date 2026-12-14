user = {
    'name':'bijith', #if use multiple keys , then the previous value will be overwrite
    'age':21,
    'place':'kottakkal',
    'asb':21
}

print(user)
print(type(user))

print(user["name"])
print(len(user))


#DICT METHODS

#keys()-retrive all keys
x=user.keys()
print(x)
print(type(x))

#values()-retrive all values
y=user.values()
print(y)

#items()-Get key value pairs
result=user.items()
print(result)
print(type(result))

#get(key,default)-safely get a value
z= user.get('name','no name') #no name works only if 'name' is not defined
print(z)

#pop(key)-remove and return value
w=user.pop('name')
print(user)
print(w)

#update(dict2)-combine one dict to another
user1 = {
    'name':'rahul', #if use multiple keys , then the previous value will be overwrite
    'age':21,
    'place':'www'
}
user2 = {
    'marks':20,
    'subject':'physics',
    'teacher':'phy'
}
user1.update(user2)
print(user1)

#clear()
user1.clear()
print(user1)