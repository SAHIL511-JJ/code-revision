# Lesson 14: Modules and Imports
# ================================
# Modules let you organize code into separate files and reuse code.


# ============================================
# PART 1: Importing Built-in Modules
# ============================================
print("--- PART 1: Built-in Modules ---")

# Python comes with many useful modules

import math

print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"2 to the power 3: {math.pow(2, 3)}")

import random

print(f"Random number 1-10: {random.randint(1, 10)}")
print(f"Random choice: {random.choice(['apple', 'banana', 'cherry'])}")

import datetime

now = datetime.datetime.now()
print(f"Current date/time: {now}")


# ============================================
# PART 2: Import Variations
# ============================================
print("\n--- PART 2: Import Styles ---")

# Method 1: Import entire module
import math
print(math.pi)

# Method 2: Import specific items
from math import pi, sqrt
print(pi)
print(sqrt(25))

# Method 3: Import with alias
import datetime as dt
print(dt.date.today())

# Method 4: Import everything (not recommended)
# from math import *


# ============================================
# PART 3: Creating Your Own Module
# ============================================
print("\n--- PART 3: Custom Modules ---")

# Any .py file is a module!
# If you have a file called myutils.py with:
#   def greet(name):
#       return f"Hello, {name}!"
#
# You can import it:
#   import myutils
#   print(myutils.greet("Sahil"))

print("To create a module:")
print("1. Create a .py file (e.g., myutils.py)")
print("2. Write functions/classes in it")
print("3. Import it in another file")


# ============================================
# PART 4: The __name__ Variable
# ============================================
print("\n--- PART 4: __name__ ---")

# Every Python file has a special variable: __name__
# If run directly: __name__ == "__main__"
# If imported: __name__ == the module name

print(f"This file's __name__: {__name__}")

# Common pattern to prevent code from running when imported:
if __name__ == "__main__":
    print("This only runs if file is executed directly!")


# ============================================
# PART 5: Useful Built-in Modules
# ============================================
print("\n--- PART 5: Useful Modules ---")

# os       - Operating system (files, folders)
# sys      - System-specific (command line args)
# json     - Read/write JSON data
# re       - Regular expressions
# time     - Time functions, sleep
# random   - Random numbers
# math     - Math functions
# datetime - Dates and times
# collections - Advanced data structures
# itertools   - Iteration tools

import os
print(f"Current directory: {os.getcwd()}")

import sys
print(f"Python version: {sys.version}")
