# --------------------------------------------
# datatypes_demo.py
# TASK 2: Variables, Data Types & Type Conversion
# --------------------------------------------

# 1. Declaring variables of different data types
age = 22                 # int
salary = 25000.50        # float
name = "Prakash"         # string
is_intern = True         # boolean

# 2. Printing values and their data types
print("Age:", age, "| Type:", type(age))
print("Salary:", salary, "| Type:", type(salary))
print("Name:", name, "| Type:", type(name))
print("Is Intern:", is_intern, "| Type:", type(is_intern))

print("-" * 40)

# 3. Arithmetic operations using numeric variables
total_income = age + salary
difference = salary - age
product = age * 2
division = salary / age

print("Total (age + salary):", total_income)
print("Difference (salary - age):", difference)
print("Product (age * 2):", product)
print("Division (salary / age):", division)

print("-" * 40)

# 4. Taking user input (input is always STRING by default)
user_age = input("Enter your age: ")
user_salary = input("Enter your salary: ")

# 5. Type conversion using try-except (error handling)
try:
    user_age_int = int(user_age)           # string to int
    user_salary_float = float(user_salary) # string to float

    print("Converted Age:", user_age_int, "| Type:", type(user_age_int))
    print("Converted Salary:", user_salary_float, "| Type:", type(user_salary_float))

    print("Yearly Bonus:", user_salary_float * 0.10)

except ValueError:
    print("❌ Invalid input! Please enter numeric values only.")

print("-" * 40)

# 6. String concatenation (proper way)
print("Hello, my name is " + name)
print("I am", age, "years old")  # using comma avoids type error

# Using f-string (recommended)
print(f"My age is {age} and my salary is {salary}")

print("-" * 40)

# 7. Demonstrating dynamic typing
value = 100
print("Value:", value, "| Type:", type(value))

value = "Now I am a string"
print("Value:", value, "| Type:", type(value))

value = 99.99
print("Value:", value, "| Type:", type(value))

print("-" * 40)

print("TASK 2 completed successfully!")
