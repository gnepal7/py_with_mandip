"""
1. Methos resolution order
s1 = son(Mother, Father) # execute the method os mother first
"""

"""
2. Method over-writing, if there is same method, the method of child will be executed.
"""
class Father:
  def skill(self):
    print("I am a Father, I have a skill: Driving")

class Son(Father):
  def skill(self):    
    print("I am a Son, I have a skill: Coding")
    super().skill()  # calling the parent class method

s1 = Son()
# s1.skill()  # Output: Son's skill: Coding

class Animal:
  def __init__(self):
    print("Animal is created")

class Dog(Animal):
  def __init__(self):
    print("Dog is created")
    super().__init__()  # calling the parent class constructor

d1 = Dog()  # Output: Animal is created, object creation

class Employee:
  def __init__(self, name, salary):
    self.name = name
    self.salary = salary

  def display(self):
    print("Name:", self.name)
    print("Salary:", self.salary)

class Developer(Employee):
  def __init__(self, name, salary, language):
    super().__init__(name, salary)  # calling the parent class constructor
    self.language = language

  def show_details(self):
    print(f"Name: {self.name}, Salary: {self.salary}, Language: {self.language}")

d1 = Developer("Alice", 50000, "Python")
d1.show_details()