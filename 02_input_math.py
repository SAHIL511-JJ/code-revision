# Lesson 2: Input and Math Operations

# 1. Getting User Input
# The input() function pauses the program and waits for the user to type something.
# It ALWAYS returns a string (text), even if you type a number.
print("--- User Input ---")
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")

# 2. Basic Math & Converting Types
# Since input() gives a string, we must convert it to int or float to do math.
print("\n--- Math Calculator ---")
str_num1 = input("Enter first number: ")
str_num2 = input("Enter second number: ")

# Convert to numbers (float handles decimals)
num1 = float(str_num1)
num2 = float(str_num2)

# Arithmetic Operators
# + (Add), - (Subtract), * (Multiply), / (Divide)
# ** (Power), % (Modulus/Remainder), // (Floor Division)

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2

print(f"Results for {num1} and {num2}:")
print(f"Addition (+): {addition}")
print(f"Subtraction (-): {subtraction}")
print(f"Multiplication (*): {multiplication}")
print(f"Division (/): {division}")

# Extra: String Concatenation vs Math Addition
print("\n--- String vs Number ---")
print("String Add (concatenation):", str_num1 + str_num2) # e.g., "10" + "20" = "1020"
print("Number Add (math):", num1 + num2)               # e.g., 10 + 20 = 30.0
