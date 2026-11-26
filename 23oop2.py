class Students:
  def __init__(self, name, age):
    self.name = name
    self.age = age
    
s1 = Students("John", 20)
# print(s1.name)
# print(s1.age)

s2 = Students("Alice", 17)
# print(s2.name)
# print(s2.age)


class Car:
  def __init__(self, name, price, color):
    self.name = name
    self.price = price
    self.color = color
    
c1 = Car("BMW", 50000, "Black")
# print(c1.name)
# print(c1.price)
# print(c1.color)

c2 = Car("Audi", 60000, "White")
# print(c2.name)
# print(c2.price)
# print(c2.color)

class Patient:
  def __init__(self, name, age, address, doctor, disease):
    self.name = name
    self.age = age
    self.address = address  
    self.doctor = doctor
    self.disease = disease
  
  def show_details(self):
    print(f"Name: {self.name}")
    print(f"Age: {self.age}")
    print(f"Address: {self.address}")
    print(f"Doctor: {self.doctor}")
    print(f"Disease: {self.disease}")
  
p1 = Patient("John", 30, "123 Main St", "Dr. Smith", "Flu")
p1.show_details()