fruits = ["apple", "banana", "mango"]
# fruits.remove("banana")
print(fruits)
# fruits.pop(1) # list item will be delete by pop()
# deleted = fruits.pop()
# print(fruits)
# print(deleted)

"""
delete with del keywords
"""
# del fruits[2]
# print(fruits)

# del fruits()
# fruits.clear()
# print(fruits)

print(len(fruits))

nums = [1, 2, 3, 4, 5, 11, 10, 8, 9, 7, 6, 13]
nums.sort()
# print(nums)
new_nums = sorted(nums)
# print(new_nums)

# nums.reverse()
# print(nums)
# print(max(nums))
# print(min(nums))
# print(sum(nums))

# doubled = []
# for n in nums:
#   doubled.append(n * 2)
# print(doubled)

trippled = [n * n for n in nums]
print(trippled)