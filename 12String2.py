"""
multiline string
"""
word = """
  This is my boo.
  It was written in 2064 bs.
  
  Its name is 'Amar Mirtyu'
"""

# print(word)

word2 = '''
  sadklfj aslkdfj
  poqweiropqwut
  lkajdslfkjw 
  
'''
# print(word2)

"""
Concatination
"""
First_name = "Shobhit"
Last_name = "Nepal"
print(First_name, Last_name)

"""
print multiple times
"""
# print("Hello Nepal\n" * 10)

"""
Membership test
"""
word4 = "aeroplane"
# print("a" in word4)
# print('b' in word4)

"""
iteration over string
"""
for ch in word4:
  # print(ch)
  pass

# print(len(word4))

"""
converting
"""
name5 = "shobhit"
# print(name5.upper())

name6 = "HARIKRIshna"
# print(name6.lower())

word9 = "My name is shobhit Nepal"
# print(word9.title())

"""
replacing 
"""
vehicle = "train"
new_vehicle = vehicle.replace("n", "p")
# print(new_vehicle)

"""
f string
"""
person = "Ramhari"
age = 25
print(f"His name is {person}. His name is {age}")

student = input("Enter your name: ")
location = input ("Enter your location: ")

print(f"My name is {student}. I live in {location}")