# Lesson 5: Data Structures (Lists, Tuples, Sets)

# 1. Lists (Mutable, Ordered)
# Create with []
print("--- 1. LISTS [] ---")
my_list = ["apple", "banana", "cherry"]
my_list.append("date")      # Add to end
my_list[0] = "apricot"      # Change item
print(f"List: {my_list}")
print(f"Item 1: {my_list[1]}")

# 2. Tuples (Immutable, Ordered)
# Create with ()
# Use tuples for data that SHOULD NOT change (e.g., coordinates, config).
print("\n--- 2. TUPLES () ---")
my_tuple = ("red", "green", "blue")
# my_tuple[0] = "yellow"    # This would cause an ERROR!
print(f"Tuple: {my_tuple}")
print(f"Item 0: {my_tuple[0]}")

# Unpacking tuples
r, g, b = my_tuple
print(f"Red: {r}, Green: {g}")

# 3. Sets (Mutable, Unordered, Unique)
# Create with {} (but empty set is set(), not {})
# Great for checking membership and removing duplicates.
print("\n--- 3. SETS {} ---")
my_set = {1, 2, 3, 3, 3, 4} # Duplicates are removed automatically
print(f"Set (no duplicates): {my_set}")

my_set.add(5)
my_set.remove(1)
print(f"Set after changes: {my_set}")

# Checking existence (Fast!)
print(f"Is 2 in set? {2 in my_set}")
print(f"Is 99 in set? {99 in my_set}")

# 4. Summary
print("\n--- Summary ---")
print("List  [] -> Ordered, Mutable, Duplicates OK")
print("Tuple () -> Ordered, Immutable, Duplicates OK")
print("Set   {} -> Unordered, Mutable, NO Duplicates")
