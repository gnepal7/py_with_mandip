"""
1. Concepts of variables in Python

> variables are containers for storing data values. In Python, 
  you don't need to declare the type of a variable explicitly; 
  it is inferred from the value assigned to it.
  = means assignment operator, that assigns a value to a variable.
"""
age = 25  # integer variable
# print(age)

""""
2. Data types in Python
> Python has several built-in data types, including:
- Integer
- Float
- String
- Boolean
"""
name = "John"  # string variable
height = 5.9  # float variable
print(name)
print(height)
print(type(age))    # <class 'int'>
print(type(name))   # <class 'str'>

rain = True  # boolean variable
print(rain)
print(type(rain))   # <class 'bool'>

"""
3. Operators in Python
> Python supports various operators for performing operations on 
  variables and values.
  +, -, *, /, %, **, // are some of the common operators.
"""
# print(5 + 3)  # addition
# print(10 - 2)  # subtraction
# print(4 * 2)  # multiplication
# print(8 / 2)  # division

# print(10 % 3)  # modulus
# print(2 ** 3)  # exponentiation
# print(7 // 2)  # floor division

age = input("Enter your age: ")  # input function to get user input
print(f"Your age is: {age}")





