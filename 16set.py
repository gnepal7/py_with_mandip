nums = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
fruits = {"apple", "banana", "kiwi", "litchi"}
# no order and duplicate value in set
# print(nums)

# fruits.add("dragon fruit")
# fruits.add("kiwi")
# print(fruits)
# fruits.remove("kiwi")

"""
math operations:
union, intersection, diff, sys diff
"""
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
"""
union symbol |
"""
# print(a | b)  
# print(a.union(b))

"""
intersection symbol &
"""
# print(a & b)
# print(a.intersection(b))

"""
difference symbol -
"""
# print(a - b)
# print(a.difference(b))
# print(b - a)

"""
symmetric difference symbol ^
collecting all besides common elements
"""
# print(a ^ b)
# print(a.symmetric_difference(b))

"""
subset, superset
"""
a = {20, 21, 22, 23, 24, 25} # superset
b = {21, 24, 25, 23, 22, 20} # subset
# print(b.issubset(a))
# print(a.issuperset(b))

"""
check is there common elements or not, should not be common elements
"""
c = {8, 9, 10, 11}
d = {12, 13, 14, 15}

print(c.isdisjoint(d))

"""
remove duplicate value from a list
"""
num3 = [1, 2, 2, 3, 4, 3, 5, 5]
new_num3 = set(num3)
print(list(new_num3))