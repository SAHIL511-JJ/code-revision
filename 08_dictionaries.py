# Lesson 8: Dictionaries
# =======================
# Dictionaries store data in KEY:VALUE pairs.
# Like a real dictionary: word -> definition.


# ============================================
# PART 1: Creating Dictionaries
# ============================================
print("--- PART 1: Creating Dictionaries ---")

# Use curly braces {} with key:value pairs
student = {
    "name": "Sahil",
    "age": 20,
    "course": "Python",
    "is_enrolled": True
}

print(student)

# Empty dictionary
empty_dict = {}


# ============================================
# PART 2: Accessing Values
# ============================================
print("\n--- PART 2: Accessing Values ---")

# Use the KEY to get the VALUE
print("Name:", student["name"])
print("Age:", student["age"])

# Safer way: .get() returns None if key doesn't exist (no error)
print("Grade:", student.get("grade"))          # None
print("Grade:", student.get("grade", "N/A"))   # "N/A" (default value)


# ============================================
# PART 3: Modifying Dictionaries
# ============================================
print("\n--- PART 3: Modifying ---")

# Add a new key
student["grade"] = "A"
print("After adding grade:", student)

# Change existing value
student["age"] = 21
print("After changing age:", student)

# Remove a key
del student["is_enrolled"]
print("After deleting is_enrolled:", student)

# Remove and return value
course = student.pop("course")
print(f"Popped course: {course}")
print("Remaining:", student)


# ============================================
# PART 4: Looping Through Dictionaries
# ============================================
print("\n--- PART 4: Looping ---")

person = {"name": "Alice", "age": 25, "city": "Delhi"}

# Loop through keys
print("Keys:")
for key in person:
    print(f"  {key}")

# Loop through values
print("Values:")
for value in person.values():
    print(f"  {value}")

# Loop through both (most useful!)
print("Key-Value pairs:")
for key, value in person.items():
    print(f"  {key} -> {value}")


# ============================================
# PART 5: Useful Methods
# ============================================
print("\n--- PART 5: Methods ---")

data = {"a": 1, "b": 2}

print("Keys:", list(data.keys()))      # ['a', 'b']
print("Values:", list(data.values()))  # [1, 2]
print("Items:", list(data.items()))    # [('a', 1), ('b', 2)]
print("Length:", len(data))            # 2
print("Is 'a' a key?", "a" in data)    # True
