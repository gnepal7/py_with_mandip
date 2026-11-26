# try:
#   print(10/"a")
# except ZeroDivisionError: # error name with except code like Typeerror, and so on.
#   print("Can not divide by zero")
# except TypeError:
#   print("Can only divide by integer")

# try :
#   print(10/0)
# except (ZeroDivisionError, TypeError): # multiple error handlers
#   print("can not divide by zero, only can divide by integer")
  
# try:
#   file = open("test.txt", "r")
# except FileNotFoundError:
#   print("File not found")

# handling all kinds of error with 'e'
# try:
#   print(10/2)
# except Exception as e:
#   print(e)
# finally:
#   print("This will always execute")
  
# generating error with raise
age = 15
if age < 18:
  raise ZeroDivisionError("Age must be greater than 18")