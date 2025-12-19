# Extras: Things to Remember
# ===========================
# Common mistakes and easy-to-forget concepts.


# 1. ORDER MATTERS in if/elif chains
# -----------------------------------
# Always check from HIGHEST to LOWEST (or most specific to least specific).

marks = 60

# ❌ WRONG (checks > 10 first, so 60 also matches!)
# if marks > 10:
#     print("bad")
# elif marks > 50:
#     print("great")  # Never reached!

# ✅ CORRECT (check highest first)
if marks > 50:
    print("great")
elif marks > 30:
    print("okay")
elif marks > 10:
    print("needs work")
else:
    print("failed")


# 2. input() ALWAYS gives a STRING
# ---------------------------------
# Even if you type 42, it's stored as "42" (text).
# You MUST convert it with int() or float() to do math.

age = input("Age: ")       # age = "25" (string)
age = int(age)             # age = 25 (number) - NOW you can do math


# 3. = vs ==
# ----------
# =  is ASSIGNMENT (put a value in a box)
# == is COMPARISON (ask if two things are equal)

x = 10      # Puts 10 into x
x == 10     # Asks: "Is x equal to 10?" → True


# 4. INDENTATION is not optional
# ------------------------------
# Python uses spaces (usually 4) to know what's inside an if/for/while.
# Mixing tabs and spaces causes errors!


# 5. Colons are required
# ----------------------
# if, elif, else, for, while, def all need a : at the end of the line.
