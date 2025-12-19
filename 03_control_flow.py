# Lesson 3: Control Flow (Decisions)

# 1. Booleans and Comparisons
# Comparison operators return True or False:
# == (Equal to), != (Not equal to)
# > (Greater than), < (Less than)
# >= (Greater/Equal), <= (Less/Equal)

print("--- Comparisons ---")
x = 10
y = 20
print(f"Is {x} equal to {y}? {x == y}")
print(f"Is {x} less than {y}? {x < y}")

# 2. The `if` Statement
# Python uses INDENTATION (spaces) to define blocks of code.
# Standard is 4 spaces.

print("\n--- Temperature Check ---")
temp = int(input("Enter current temperature (C): "))

if temp > 30:
    print("It's a hot day! Stay hydrated.")
elif temp > 20:
    # This runs only if the first `if` was False AND this condition is True
    print("It's a nice pleasant day.")
elif temp > 10:
    print("It's a bit chilly.")
else:
    # Runs if NONE of the above were True
    print("It's cold! Wear a jacket.")

print("This line runs no matter what (it's not indented).")

# 3. Logical Operators (and, or, not)
print("\n--- Access Control ---")
age = int(input("Enter your age: "))
has_ticket = input("Do you have a ticket? (yes/no): ")

# lower() converts "Yes" -> "yes" to make it case-insensitive
if age >= 18 and has_ticket.lower() == "yes":
    print("Access Granted: Welcome!")
elif age >= 18 and has_ticket.lower() != "yes":
    print("Access Denied: You need a ticket.")
else:
    print("Access Denied: You are too young.")
