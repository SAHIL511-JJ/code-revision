# Extras: Dictionary Methods
# ============================
# Quick reference for all useful dictionary methods.


person = {"name": "Sahil", "age": 20, "city": "Delhi"}


# ============================================
# ACCESSING
# ============================================
print(person["name"])              # Sahil (error if key missing)
print(person.get("name"))          # Sahil
print(person.get("country", "N/A")) # N/A (default if missing)


# ============================================
# GETTING KEYS, VALUES, ITEMS
# ============================================
print("keys:", list(person.keys()))       # ['name', 'age', 'city']
print("values:", list(person.values()))   # ['Sahil', 20, 'Delhi']
print("items:", list(person.items()))     # [('name', 'Sahil'), ...]


# ============================================
# ADDING / UPDATING
# ============================================
person["email"] = "sahil@test.com"   # Add new key
person["age"] = 21                   # Update existing key
print("after add/update:", person)

# Update multiple at once
person.update({"age": 22, "country": "India"})
print("after update():", person)


# ============================================
# REMOVING
# ============================================
data = {"a": 1, "b": 2, "c": 3}

del data["a"]                # Delete key
print("after del:", data)

value = data.pop("b")        # Remove and return value
print("popped:", value)

last = data.popitem()        # Remove and return last item
print("popitem:", last)

# data.clear()               # Remove all


# ============================================
# CHECKING
# ============================================
person = {"name": "Sahil", "age": 20}

print("name in person:", "name" in person)    # True
print("email in person:", "email" in person)  # False


# ============================================
# COPYING
# ============================================
original = {"a": 1, "b": 2}
copy1 = original.copy()       # Proper copy
copy2 = dict(original)        # Constructor copy

# DON'T: same_ref = original (both point to same dict!)


# ============================================
# SETTING DEFAULTS
# ============================================
data = {"a": 1}

# setdefault: get value, or set it if missing
data.setdefault("b", 2)  # 'b' doesn't exist, so set it to 2
data.setdefault("a", 99) # 'a' exists, so don't change it
print("after setdefault:", data)  # {'a': 1, 'b': 2}


# ============================================
# CREATING FROM KEYS
# ============================================
keys = ["x", "y", "z"]
new_dict = dict.fromkeys(keys, 0)  # All values = 0
print("fromkeys:", new_dict)  # {'x': 0, 'y': 0, 'z': 0}
