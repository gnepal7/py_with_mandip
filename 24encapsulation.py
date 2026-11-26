"""
1. Public variable can changed on object
2. Protected variable generally starts with underscore(_)
3. Private variable generally starts with double underscore(__)
"""
# class Car:
#   def __init__(self, name, price):
#     self.name = name
#     self.price = price

# c1 = Car("BMW", 100000)

class School:
  def __init__(self, name, estd):
    self._name = name
    self._estd = estd
  
  # printing with method is good habit
  def show_info(self):
    print(f"School Name: {self._name}, Established: {self._estd}")

s1 = School("ABC", 1990)
# s1._name = "XYZ"  # This is allowed but not recommended
# print(s1._name)  # Output: XYZ
# print(s1._estd)  # Output: 1990
s1.show_info()  # Output: School Name: XYZ, Established: 1990

"""
using or private with example
> There is actually no true private variables in Python. But we can use 
  double underscore to make a variable private. It will not be accessible 
  from outside the class.
> It can be done with name mangling. The variable name will be changed 
  to _ClassName__VariableName.
"""
class Car:
  def __init__(self, name, price):
    self.__name = name
    self.__price = price

c1 = Car("BMW", 100000)
# c1.__name = "Audi"  # This will not change the private variable
# print(c1.__name)  # This will raise an AttributeError
print(c1._Car__name)  # Output: BMW
print(c1._Car__price)  # Output: 100000