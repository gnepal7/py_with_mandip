"""
1. Single inheritance: one class inherits from another class.
"""

class Father:
  def skill(self):
    print("I am a Father, I have a skill: Driving")

"""
inside the class(Father), Father is parent class here.
"""

class Son(Father):
  def skill2(self):
    print("I am a Son, I have a skill: Coding")

# s1 = Son()
# s1.skill()  # Output: Father's skill: Driving
# s1.skill2()  # Output: Son's skill: Coding

"""
2. Multi level inheritance: one class inherits from another class.
"""
class Grandfather:
  def skill1(self):
    print("I am a Grandfather, I have a skill: Farming")

class Father(Grandfather):
  def skill2(self):
    print("I am a Father, I have a skill: Driving")

class Son(Father):
  def skill3(self):
    print("I am a Son, I have a skill: Coding")

# s1 = Son()
# s1.skill1()  # Output: Grandfather's skill: Farming
# s1.skill2()  # Output: Father's skill: Driving
# s1.skill3()  # Output: Son's skill: Coding

"""
3. Multiple inheritance: one class inherits from multiple classes.
"""
class Father:
  def skill1(self):
    print("I am a Father, I have a skill: Driving")

class Mother:
  def skill2(self):
    print("I am a Mother, I have a skill: Cooking")

class Son(Father, Mother):
  def skill3(self):
    print("I am a Son, I have a skill: Coding")

s1 = Son()
s1.skill1()  # Output: Father's skill: Driving
s1.skill2()  # Output: Mother's skill: Cooking
s1.skill3()  # Output: Son's skill: Coding

"""
4. Hierarchical inheritance: multiple classes inherit from a single class.
"""



