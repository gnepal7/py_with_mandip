# nothing can not be done in tuple like edit, change, append or insert new.
# should be , after a item(s). It can be presented without () too. But, should be seperated with ,.
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# print(numbers)
# print(type(numbers))
# print(numbers[3])

fruits = ("apple", "banana", "mango", "orange", "watermelon", "guava")
# print(fruits[1:4])
# print(fruits[::-1])

"""
adding methods in tuple
"""
num1 = (1, 2, 3, 4)
num2 = (5, 7, 6, 8, 9)
print(num1 + num2)

"""
unpacking
"""
details = ("ram", 35, "Kathmandu", 60000)

name, age, location, salary = details
name, *others, salary = details
# print(details)
# print(name)
# print(others)
"""
ignore
"""
name, _, _, salary = details
print(name)
print(salary)