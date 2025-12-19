# Extras: List Methods
# =====================
# Quick reference for all useful list methods.


numbers = [3, 1, 4, 1, 5, 9, 2, 6]
fruits = ["apple", "banana", "cherry"]


# ============================================
# ADDING ITEMS
# ============================================
fruits.append("date")       # Add to end
print("append:", fruits)

fruits.insert(1, "apricot") # Insert at index 1
print("insert:", fruits)

fruits.extend(["fig", "grape"])  # Add multiple items
print("extend:", fruits)


# ============================================
# REMOVING ITEMS
# ============================================
fruits.remove("banana")     # Remove first occurrence
print("remove:", fruits)

popped = fruits.pop()       # Remove and return last item
print("pop:", popped)

popped_at = fruits.pop(0)   # Remove at specific index
print("pop(0):", popped_at)

fruits.clear()              # Remove all items
print("clear:", fruits)


# ============================================
# FINDING ITEMS
# ============================================
nums = [1, 2, 3, 2, 4, 2]

print("index of 3:", nums.index(3))  # First index of value
print("count of 2:", nums.count(2))  # How many times 2 appears
print("is 5 in list?:", 5 in nums)   # Check membership


# ============================================
# SORTING
# ============================================
numbers = [3, 1, 4, 1, 5, 9]

numbers.sort()              # Sort in place (ascending)
print("sorted:", numbers)

numbers.sort(reverse=True)  # Sort descending
print("reverse sorted:", numbers)

numbers.reverse()           # Reverse the list
print("reversed:", numbers)


# ============================================
# COPYING
# ============================================
original = [1, 2, 3]
copy1 = original.copy()     # Proper copy
copy2 = original[:]         # Slice copy (also works)
copy3 = list(original)      # Constructor copy

# DON'T DO THIS: same_ref = original (both point to same list!)


# ============================================
# OTHER USEFUL FUNCTIONS
# ============================================
nums = [5, 2, 8, 1, 9]

print("length:", len(nums))     # 5
print("min:", min(nums))        # 1
print("max:", max(nums))        # 9
print("sum:", sum(nums))        # 25
print("sorted copy:", sorted(nums))  # Returns new sorted list
