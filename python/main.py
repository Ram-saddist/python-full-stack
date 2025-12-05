# import math_operations

# print(math_operations.add(10,5))
# print(math_operations.sub(8,4))

# from math_operations import add,sub
# print(add(9,8))
# print(sub(6,3))

# from my_package import math,string #in this we import the modules from a package
# print(math.multiply(8,8)) # we are accessing a method in a module
# print(string.to_upper("ram teja")) # we are accessing a method in a module

from my_package import * 
print(multiply(8,8))
print(to_upper("teja"))