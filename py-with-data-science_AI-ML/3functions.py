def greet():
  print("Good Morning")

# greet()

"""
use of parameters in function
"""
def increase_marks(marks):
  marks = marks + 30
  return marks

# new_marks = increase_marks(int(input("Enter your marks: ")))
# print(new_marks)

"""
challenge1 : lets say Nepal has traffic fine rs. 1500 and 20% of the money is 
  contributed to road construction. Make a function that can calculate money for
  the road construction.
"""
def find_money_construction(number_of_people):
  total_money = 1500 * number_of_people
  money_for_construction = 20 / 100 * total_money
  return money_for_construction

# money_allocated_for_road_construction = find_money_construction(int(input("Enter number of people: ")))
# print(f"Money allocated for road construction: {money_allocated_for_road_construction}")

"""
variable scope in function
1. local variable: created inside a function.
2. global variable: created outside a function.
"""

"""
function with multiple argument
"""
def find_volume(length, breadth, height):
  volume = length * breadth * height
  return volume

# new_volume = find_volume(int(input("Enter length: ")), int(input("Enter breadth: ")), int(input("Enter height: ")))
# print(f"Volume of the box is: {new_volume}")

"""
Challenge 2: Education Fund
Let's say Nepal collects Rs. 2,500 as a traffic fine, and 15% of the money is 
contributed to the education fund.
Write a function to calculate the amount allocated to the education fund.
"""
def education_fund(number_of_people):
  collected_money = 2500 * number_of_people
  return collected_money * 15 / 100

# amount_for_edu_fund = education_fund(int(input("Enter number of people: ")))
# print(f"Amount allocated for education fund: {amount_for_edu_fund}")

"""
Challenge 3: Hospital Development
Let's say a hospital receives Rs. 500,00000 in donations, and 25% of the total 
amount is allocated to hospital development.
Write a function to calculate the development budget.
"""
def find_development_budget(donation_amount):
  return donation_amount * 0.25

# development_budget = find_development_budget(int(input("Enter donation amount:")))
# print(f"Development budget for hospital: {development_budget}")

"""
Challenge 4: Employee Bonus
Let's say an employee earns Rs. 45,000 monthly, and the company provides 
a 10% bonus based on their monthly salary.
Write a function to calculate the employee's bonus amount.
"""
def calculate_employee_bonus(monthly_salary):
  return monthly_salary * 0.10
# employee_bonus = calculate_employee_bonus(int(input("Enter monthly salary: ")))
# print(f"Employee bonus amount: {employee_bonus}")

"""
Challenge 5: Government Tax
Let's say a customer purchases goods worth Rs. 12,000, and the government 
charges 13% VAT on the total purchase amount.
Write a function to calculate the VAT amount.
"""
def calculate_vat(purchase_amount):
  return purchase_amount * 0.13

vat_amount = calculate_vat(int(input("Enter purchase amount:")))
print(f"VAT amount: {vat_amount}")