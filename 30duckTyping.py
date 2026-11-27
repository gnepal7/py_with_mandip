"""
method can works with any object that implements the method, 
regardless of its class,

"""
class Bird:
  def fly(self):
    print("Bird can fly")

class Aeroplane:
  def fly(self):
    print("Aeroplane can fly")
    
b1 = Bird()
a1 = Aeroplane()

def do_fly(object):
  object.fly()

do_fly(b1)
do_fly(a1)