# find positive, odd/even or negative number
# num = -345
# if num >= 0:
#   if num % 2 == 0:
#     print("Even, positive number")
#   else:
#     print("Odd, positive number")  
# else:
#   print("Negative number")

# age = 24
# has_license = True
# if age >= 18:
#   if has_license == True:
#     print("You can drive")
#   else:
#     print("You need license to drive")
# else:
#   print("You are under age")

# temperature = 14
# time = "afternoon"
# if temperature <= 15:
#   if time == 'morning':
#     print("Cold Morning")
#   elif time == 'afternoon':
#     print("Cold afternoon")
#   else:
#     print("Cold evening")
# else:
#   print("How weather")
  
has_ticket = True
age = 15

if has_ticket:
  print("You can enter.")
  if age <= 16:
    print("You will get discount")
  else:
    print("You will not get discount")
else:
  print("You need ticket to enter.")