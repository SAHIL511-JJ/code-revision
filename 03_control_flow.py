# Lesson 3: Control Flow (Making Decisions)
# ==========================================
# Programs need to make choices, just like you do every day.
# "If it's raining, take an umbrella. Otherwise, don't."


# ============================================
# PART 1: TRUE or FALSE (Booleans)
# ============================================
# Python can answer yes/no questions. The answer is either True or False.

print("--- PART 1: True or False ---")

age = 18
print(f"age = {age}")

# Question: Is age equal to 18?
print("Is age == 18?  Answer:", age == 18)   # True

# Question: Is age greater than 21?
print("Is age > 21?   Answer:", age > 21)    # False

# CHEAT SHEET:
# ==  means "is equal to?"
# !=  means "is NOT equal to?"
# >   means "is greater than?"
# <   means "is less than?"
# >=  means "is greater than or equal to?"
# <=  means "is less than or equal to?"


# ============================================
# PART 2: THE IF STATEMENT
# ============================================
# The if statement lets your program make decisions.
#
# SYNTAX:
#   if <condition>:
#       <do this if condition is True>
#   elif <another condition>:
#       <do this if the first was False, but this one is True>
#   else:
#       <do this if ALL above conditions were False>

print("\n--- PART 2: If Statement (Weather Check) ---")

temperature = int(input("Enter the temperature (in Celsius): "))

if temperature > 30:
    print("🥵 It's HOT! Drink water.")
elif temperature > 20:
    print("😊 Nice weather!")
elif temperature > 10:
    print("🧥 A bit cold. Wear a light jacket.")
else:
    print("🥶 FREEZING! Stay warm!")

# IMPORTANT: Python uses INDENTATION (the 4 spaces) to know what belongs to the 'if'.
# The print below is NOT indented, so it runs no matter what.
print("(This message always prints)")


# ============================================
# PART 3: COMBINING CONDITIONS (and, or, not)
# ============================================
# Sometimes you need to check multiple things at once.
#
# "and" = BOTH conditions must be True
# "or"  = At least ONE condition must be True
# "not" = Flips True to False, and False to True

print("\n--- PART 3: and / or ---")

has_license = True
has_car = False

# Example using 'and' - BOTH must be true to drive
if has_license and has_car:
    print("You can drive!")
else:
    print("You can't drive yet.")

# Example using 'or' - Either one is enough
if has_license or has_car:
    print("You have at least one thing needed to drive.")


# ============================================
# PART 4: PRACTICE (Movie Ticket)
# ============================================
print("\n--- PART 4: Movie Ticket ---")

age = int(input("Enter your age: "))

if age < 5:
    print("🎟️ FREE ticket!")
elif age <= 12:
    print("🎟️ Child ticket: ₹50")
elif age <= 60:
    print("🎟️ Adult ticket: ₹150")
else:
    print("🎟️ Senior ticket: ₹80")
