"""
class, object, and function definitions for 22oop.py
- inside class should be attribute/property and method/function definitions
"""
class Car:
  wheels = 4
  price = 10000
  color = "red"
  # method/function definition
  def speed(self):
    print("Car is moving at 100 km/h")
  def quality(self):
    print("Car is of good quality")
c1 = Car() #Object of class Car
c2 = Car() #Object of class Car
# print(c1.wheels) #Accessing attribute of class Car
# print(c1.color)
# c2.speed() #Accessing method of class Car
# c1.quality() #Accessing method of class Car

class Product:
  price = 100
  rating = 4.5
  in_stock = True
  
  def quality(self):
    print("Product is of good quality")
    
  def stock_status(self):
    print("Product is in stock" if self.in_stock else "Product is out of stock")
  
p1 = Product() #Object of class Product
print(p1.price) #Accessing attribute of class Product
print(p1.rating)
print(p1.in_stock)
p1.quality()
p1.stock_status()