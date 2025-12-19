# Lesson 11: Exception Handling
# ==============================
# Errors happen. Exception handling prevents your program from crashing.


# ============================================
# PART 1: What Happens Without Handling?
# ============================================
print("--- PART 1: The Problem ---")

# Without handling, one error stops EVERYTHING
# num = int("hello")  # This would crash: ValueError

print("We can avoid crashes with try/except!")


# ============================================
# PART 2: Try / Except
# ============================================
print("\n--- PART 2: try/except ---")

try:
    num = int("hello")  # This will fail
except:
    print("Oops! That wasn't a number.")

print("Program continues normally!")


# ============================================
# PART 3: Catching Specific Errors
# ============================================
print("\n--- PART 3: Specific Errors ---")

try:
    x = 10 / 0
except ZeroDivisionError:
    print("You can't divide by zero!")
except ValueError:
    print("Invalid value!")
except Exception as e:
    print(f"Some other error: {e}")


# ============================================
# PART 4: else and finally
# ============================================
print("\n--- PART 4: else & finally ---")

try:
    result = 10 / 2
except ZeroDivisionError:
    print("Division error!")
else:
    # Runs ONLY if no exception occurred
    print(f"Success! Result: {result}")
finally:
    # ALWAYS runs, error or not (good for cleanup)
    print("This always runs.")


# ============================================
# PART 5: Raising Your Own Errors
# ============================================
print("\n--- PART 5: raise ---")

def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    print(f"Age is valid: {age}")

try:
    check_age(-5)
except ValueError as e:
    print(f"Caught error: {e}")


# ============================================
# PART 6: Common Exception Types
# ============================================
# ValueError      - Wrong type of value (int("abc"))
# TypeError       - Wrong type (len(5))
# ZeroDivisionError - Dividing by zero
# FileNotFoundError - File doesn't exist
# IndexError      - List index out of range
# KeyError        - Dictionary key doesn't exist
# NameError       - Variable not defined
