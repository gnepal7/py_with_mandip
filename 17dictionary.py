info = {
  "name": "Shobhit",
  "age": "42", 
  "location": "Mid Baneswor, Kathmandu",
  "Salary": 70000
}
# print(info)
# print(info["location"])

info["genter"] = "male"
info["name"]  = "Gopal"
# print(info.get("noun", "not found in the dictionary"))

# print(info)
# info.pop("genter")
# info.popitem()
# print(info)

# del info
# info.clear()
# print(info)

# print(info.keys())
# print(info.values())
# print(info.items())

# for key in info:
#   print(key)

# for value in info.values():
#   print(value)

for k, v in info.items():
  print(f"{k}: {v}")