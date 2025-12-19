# Lesson 6: Functions

# 1. Defining a Function
# Functions are reusable blocks of code.
# Use 'def' keyword.

def greet():
    print("Hello! Welcome to Python functions.")

print("--- Basic Function ---")
greet()  # Calling the function

# 2. Parameters and Arguments
# Pass data into functions.
def greet_person(name):
    print(f"Hello, {name}!")

print("\n--- Function with Arguments ---")
greet_person("Alice")
greet_person("Bob")

# 3. Return Values
# Functions can send data back.
def add_numbers(a, b):
    result = a + b
    return result

print("\n--- Return Values ---")
sum_val = add_numbers(5, 7)
print(f"5 + 7 = {sum_val}")

print(f"10 + 20 = {add_numbers(10, 20)}")

# 4. Default Arguments
def describe_pet(pet_name, animal_type="dog"):
    print(f"I have a {animal_type} named {pet_name}.")

print("\n--- Default Arguments ---")
describe_pet("Buddy")             # Uses default "dog"
describe_pet("Whiskers", "cat")   # Overrides default

# 5. Practice: Calculator
def calculator(num1, num2, operation):
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero"
    else:
        return "Unknown operation"

print("\n--- Calculator Verification ---")
print("Add 10, 5:", calculator(10, 5, "add"))
print("Divide 10, 0:", calculator(10, 0, "divide"))
