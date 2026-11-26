"""
file = open("fruits.txt", "w") # erase new text while in write mode
file = open("fruits.txt", "a") # appends new text while in append mode
# file = open("ram.txt", "w")
file.write("Apple, Mango, Banana, Orange, Watermelon")
file.write("\nThis is new line")
file.close()
"""


file = open("fruits.txt", "r")
# content = file.read() #displays all content
# content1 = file.readline() #displays onle a line
# content2 = file.readline()
# print(content1)
# print(content2)

# line = file.readline()
# while line:
#   print(line, end = "")
#   line = file.readline()

# lines = file.readlines() # all content dislay in array/list form
# new_lines = [line.strip() for line in lines ]
# print(lines)
# print(new_lines)

# file.close()
"""
modern way of reading
"""
with open("fruits.txt", "a") as file:
  file.write("\nHello new line.")

with open("fruits.txt", "r") as file:
  content = file.read()
  print(content)