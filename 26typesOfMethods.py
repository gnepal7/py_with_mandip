"""
There are mainly 3 types of methods:
1. Instance Methods: These methods are defined within a class and operate on 
  instances of that class. They take 'self' as the first parameter, which 
  refers to the instance of the class. It is like a calling with OBJECT.
"""
"""
2. Class Methods: These methods are defined within a class and operate on the 
  class itself rather than on instances. They take 'cls' as the first 
  parameter, which refers to the class itself. Class methods are defined using
  the @classmethod decorator.
"""
class Organization:
  name = "TechCorp"
  
  @classmethod
  def change_name(cls, new_name):
    cls.name = new_name
# print(Organization.name)  # Output: TechCorp
Organization.change_name("InnovateTech")
# print(Organization.name)  # Output: InnovateTech

"""
3. Static Methods: These methods are defined within a class but do not operate 
  on instances or the class itself. They do not take 'self' or 'cls' as 
  parameters. Static methods are defined using the @staticmethod decorator. Data
  can not be accessed or modified in static methods. It is like a calling 
  without OBJECT. This method can be used onto utilities functions.
"""
class Student:
  @staticmethod
  def greet():
    return "Hello, welcome to the Student Portal!"

# print(Student.greet())  # Output: Hello, welcome to the Student Portal!

class MyMath:
  @staticmethod
  def add(a, b):
    return a + b

  def subtract(a, b):
    return a - b
  
print(MyMath.add(5, 3))  # Output: 8
print(MyMath.subtract(5, 3))  # Output: 2

class Checker:
  @staticmethod
  def check_odd_even(num):
    if num % 2 == 0:
      return "Even"
    else:
      return "Odd"

print(Checker.check_odd_even(10))  # Output: Even
print(Checker.check_odd_even(7))   # Output: Odd