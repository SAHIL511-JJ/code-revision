# Lesson 1: Basics, Variables, and Printing

# 1. Printing to the console
# The print() function displays text or numbers on the screen.
print("Hello, World!") 

# 2. Variables
# In Python, you don't need to declare the type (like int or string). 
# You just assign a value to a name.

# String (text)
message = "Welcome to Python"
print(message)

# Integer (whole number)
age = 25
print("Age:", age)

# Float (decimal number)
price = 19.99
print("Price:", price)

# Boolean (True or False)
is_learning = True
print("Is learning:", is_learning)

# 3. f-Strings (Formatted Strings)
# This is the modern way to combine text and variables.
# Put an 'f' before the quotes and use {} for variables.
intro = f"My age is {age} and the price is {price}"
print(intro)

# 4. Checking Types
# You can check the type of a variable using type()
print("Type of age:", type(age))       # <class 'int'>
print("Type of price:", type(price))   # <class 'float'>
