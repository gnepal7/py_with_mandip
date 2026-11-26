def greet(name): #parameter
  print(f"Good Morning {name}")
  
# greet("Shobhit")  

def hello():
  print("Hello Kathmandu")

# hello()

def add(a, b):
  print(a + b)  
  
# add(3, 6)

def substract(x, y):
  print(x - y)

# substract(43, 33)

def findSquare(n):
  return(n ** 2)

# print(findSquare(5))

def info(name = "Hari", age = 31, location = "Old Baneswor"):
  return f"My name is {name}, age is {age}, live in {location}"

# print(info("Shobhit", 42, "mid baneswor"))
# print(info(age = 42, location= "mid baneswor", name="Gopal"))
# print(info())

"""
*args, **kwargs
"""
def info2(*details): #args, is able to set multile values in a parameter(s)
  print(details)

info2("Gopal", 42, "Kathmandu", 30000)

def info3(**details): #kwargs, is able to set key and vaules in a parameter(s)
  print(details)

info3(name = "Shobhit", age = 42, location = "Kathmandu", salary = 60000)