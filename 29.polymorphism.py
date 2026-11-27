"""
same method(s), different output based on its object type, 
this is called polymorphism.

"""
class Dog:
  def sound(self):
    print("Dog Barks")

class Cat:
  def sound(self):
    print("Cat Meows")

d1 = Dog()
c1 = Cat()
# d1.sound()  # Output: Dog Barks
# c1.sound()  # Output: Cat Meows

def make_sound(animal):
  animal.sound()

make_sound(d1)  # Output: Dog Barks
make_sound(c1)  # Output: Cat Meows