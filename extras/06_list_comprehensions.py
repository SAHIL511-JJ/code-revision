# Extras: List Comprehensions
# =============================
# A concise way to create lists. Very Pythonic!


# ============================================
# BASIC SYNTAX
# ============================================
print("--- Basic List Comprehension ---")

# Old way (loop)
squares_old = []
for x in range(5):
    squares_old.append(x ** 2)

# New way (list comprehension)
squares = [x ** 2 for x in range(5)]

print("Squares:", squares)  # [0, 1, 4, 9, 16]


# ============================================
# WITH CONDITION (filter)
# ============================================
print("\n--- With Condition ---")

# Only even numbers
evens = [x for x in range(10) if x % 2 == 0]
print("Evens:", evens)  # [0, 2, 4, 6, 8]

# Only positive numbers
numbers = [-2, -1, 0, 1, 2, 3]
positives = [x for x in numbers if x > 0]
print("Positives:", positives)  # [1, 2, 3]


# ============================================
# TRANSFORM AND FILTER
# ============================================
print("\n--- Transform + Filter ---")

# Square only even numbers
result = [x ** 2 for x in range(10) if x % 2 == 0]
print("Squared evens:", result)  # [0, 4, 16, 36, 64]


# ============================================
# WITH STRINGS
# ============================================
print("\n--- Strings ---")

words = ["Hello", "World", "Python"]

# Lowercase all
lower = [word.lower() for word in words]
print("Lower:", lower)

# Get lengths
lengths = [len(word) for word in words]
print("Lengths:", lengths)

# Filter by length
long_words = [word for word in words if len(word) > 5]
print("Long words:", long_words)


# ============================================
# NESTED LOOPS
# ============================================
print("\n--- Nested Loops ---")

# Create combinations
colors = ["red", "green"]
sizes = ["S", "M", "L"]

combos = [(color, size) for color in colors for size in sizes]
print("Combos:", combos)

# Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat = [item for sublist in nested for item in sublist]
print("Flattened:", flat)  # [1, 2, 3, 4, 5, 6]


# ============================================
# IF-ELSE IN COMPREHENSION
# ============================================
print("\n--- If-Else ---")

# Note: if-else goes BEFORE the for (different position!)
numbers = [1, 2, 3, 4, 5]
labels = ["even" if x % 2 == 0 else "odd" for x in numbers]
print("Labels:", labels)


# ============================================
# DICT AND SET COMPREHENSIONS
# ============================================
print("\n--- Dict & Set Comprehensions ---")

# Dictionary comprehension
squares_dict = {x: x ** 2 for x in range(5)}
print("Dict:", squares_dict)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Set comprehension (removes duplicates)
nums = [1, 2, 2, 3, 3, 3]
unique_squares = {x ** 2 for x in nums}
print("Set:", unique_squares)  # {1, 4, 9}
