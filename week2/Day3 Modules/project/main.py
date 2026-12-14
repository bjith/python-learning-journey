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