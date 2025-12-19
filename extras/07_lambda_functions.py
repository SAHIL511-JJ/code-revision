# Extras: Lambda Functions
# =========================
# Small anonymous functions for quick, one-line operations.


# ============================================
# WHAT IS A LAMBDA?
# ============================================
print("--- What is Lambda? ---")

# Regular function
def add(x, y):
    return x + y

# Same thing as lambda
add_lambda = lambda x, y: x + y

print("Regular:", add(2, 3))
print("Lambda:", add_lambda(2, 3))

# Syntax: lambda arguments: expression
# - No 'def', no 'return' keyword
# - Must be a single expression


# ============================================
# COMMON USES
# ============================================
print("\n--- Common Uses ---")

# 1. With sorted() for custom sorting
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

# Sort by grade
by_grade = sorted(students, key=lambda s: s["grade"])
print("By grade:", [s["name"] for s in by_grade])

# Sort by name
by_name = sorted(students, key=lambda s: s["name"])
print("By name:", [s["name"] for s in by_name])


# 2. With map()
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print("Squared:", squared)


# 3. With filter()
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Evens:", evens)


# ============================================
# WHEN TO USE
# ============================================
print("\n--- When to Use ---")

# ✅ Use lambda when:
# - You need a simple, one-time function
# - Passing a function as an argument (like in sorted, map, filter)

# ❌ DON'T use lambda when:
# - Logic is complex (use regular function)
# - You need to reuse the function (give it a proper name)


# ============================================
# EXAMPLES
# ============================================
print("\n--- More Examples ---")

# Check if positive
is_positive = lambda x: x > 0
print("Is 5 positive?", is_positive(5))
print("Is -3 positive?", is_positive(-3))

# Get last character
last_char = lambda s: s[-1]
print("Last char of 'hello':", last_char("hello"))

# Max of two
maximum = lambda a, b: a if a > b else b
print("Max of 7, 3:", maximum(7, 3))
