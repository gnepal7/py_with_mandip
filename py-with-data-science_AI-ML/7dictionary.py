"""
Dictionaries in Python
"""
fruits = {
  "apple": 20,
  "banana": 15,
  "mango": 23,
  "orange": 18,
  "watermelon": 30,
  "kiwi": 25
}
# add in dictionary
fruits["guava"] = 22
print(fruits)
# edit in dictionary
fruits["banana"] = 17
print(fruits)
# delete in dictionary
fruits.popitem()
print(fruits)

"""
open file and read data from file
"""
f = open("newFile.txt", "r")
# read data from file
print(f.read())
# close file
f.close()
# write data in file with append mode
# w mode will overwrite the existing data in the file
f = open("newFile.txt", "a")
f.write("\nThis is a new line added to the file.")
f.close()

# create a new file and write data in it
f = open("newFile2.txt", "a")
f.write("This erases old data.")
f.write("\nThis is a new line added to the file.")
f.close()

# delete a file
import os
os.remove("newFile2.txt")