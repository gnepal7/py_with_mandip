# age = 21
# if age >= 18:
#   print("You are eligible to vote.")
# else:
#   print("You are not eligible to vote.")

"""
normal boolean expression, string with value, and number greater then 0 represents
true, while 0, empty string, and None represents false.
"""
if "OK":
  print("This  will always execute.")
  
vehicle = "bus"
if vehicle == "bike":
  print("You have to pay 100 rupees.")
elif vehicle == "taxi":
  print("You have to pay 300 rupees.")
elif vehicle == "car":
  print("You have to pay 500 rupees.")
else:
  print("Error: Invalid vehicle type.")

"""
comparison operators:
==  : equal to
!= : not equal to
< : less than
> : more than
<= : less than or equal to
>= : greater than or equal to
"""
roll_no = 4
if roll_no != 7:
  print("You can enter into classroom")