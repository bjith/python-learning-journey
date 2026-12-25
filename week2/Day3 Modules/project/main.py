## 1.Import the Entire Module
import calculator
print(calculator.addition(10,30))
print(calculator.square(5))

## 2.Import Specific Functions
from calculator import addition
print(addition(1,2))

## 3.Import with an Alias
import calculator as c
print(c.multiply(4,2))

## 4. Import Everything(contents)
from calculator import *
print(divide(100,20))

##Converting python to json and vice versa

##dumps() -  python-dict --> json (Serializaion)
import json
data={
    'name':'Bijith',
    'age' : 22,
    'city' : 'Kottakkal'
}
json_data=json.dumps(data) #python-dict --> json
print(type(json_data))
# print(json_data)

##loads()-  json --> python data (Deserialization)
pydata=json.loads(json_data) #json --> python data
print(type(pydata))