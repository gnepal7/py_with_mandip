"""
List can store multiple variables inside [] seperated with comma(,)
"""
fruits = ["apple", "orange", "banana", "pineapple", "kiwi", "jackfruit"]

days = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]

"""
indexing starts with 0, 1, 2, ...
negative indexing is useful for counting from the last item, with -1, -2, -3, ...
"""
# print(fruits[1])
# print(days[3])
# print(days[-3])

"""
slicing positive and negative item where first included and last is not.
"""
# print(days[1:3])
# print(days[-4:-1])
# print(days[-4:])
# print(days[3:])

"""
changing list single element
"""
days[1] = "Mon"
days[1:4] = ["M", "T", "W", "Z"]
print(days[:7])

"""
counting the elements inside the list
"""
# print(len(days))

"""
sorted gives sorted in alphebetical or numerical order
"""
# print(sorted(days))

"""
sum(), max(), min()
"""
weights = [70, 45, 54, 34, 78, 91, 94, 32, 27]
# print(sorted(weights))
# print(min(weights))
# print(max(weights))
# print(sum(weights))

"""
add items to the list : append()
"""
days.append("Adday")
# print(days)
# print(days.pop())
# print(days)

"""
check if item is in list or not
"""
print("friday" in days)
print("rday" in days)

"""
items in list are in order, allows duplicate, changable []
items in tuple are in order, unchangable, ()
items in set are in random order, {}
"""