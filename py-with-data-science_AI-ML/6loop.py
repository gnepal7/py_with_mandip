"""
for loops
"""
fruits = ["apple", "banana", "mango", "orange", "watermelon", "guava"]
# for fruit in fruits:
#   print(fruit)
"""
importance of the for loops
"""
friends = ["ram", "shyam", "hari", "gita", "sita", "nabin"]
# for friend in friends:
#   print(f"{friend.title()} is my friend")

"""
using range() to iterate numbers from 1 to...
"""
# for i in range(10):
#   print(i+1)

"""
while loop
"""
n = 0
# while n < 10:
#   print(n + 1)
#   n += 1

"""
list comprehension before and after
"""
numbers = [25, 50, 60, 65, 93, 91, 50, 43, 45, 84, 83, 82, 81, 80]
# pass_marks = []
# for number in numbers:
#   if number > 40:
#     pass_marks.append(number)
# print(pass_marks)

pass_marks1 = [number for number in numbers if number > 40]
print(pass_marks1)
print(sorted(pass_marks1))