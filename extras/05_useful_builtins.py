# Extras: Useful Built-in Functions
# ====================================
# Python functions you should know for interviews.


# ============================================
# enumerate() - Get index AND value in loops
# ============================================
print("--- enumerate() ---")

fruits = ["apple", "banana", "cherry"]

# Without enumerate (ugly)
# for i in range(len(fruits)):
#     print(i, fruits[i])

# With enumerate (clean!)
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")


# ============================================
# zip() - Combine multiple lists
# ============================================
print("\n--- zip() ---")

names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["NYC", "LA", "Chicago"]

for name, age, city in zip(names, ages, cities):
    print(f"{name} is {age} from {city}")

# Create dict from two lists
name_age = dict(zip(names, ages))
print("Zipped dict:", name_age)


# ============================================
# map() - Apply function to every item
# ============================================
print("\n--- map() ---")

numbers = [1, 2, 3, 4, 5]

# Double each number
doubled = list(map(lambda x: x * 2, numbers))
print("Doubled:", doubled)

# Convert strings to integers
str_nums = ["1", "2", "3"]
int_nums = list(map(int, str_nums))
print("Converted:", int_nums)


# ============================================
# filter() - Keep items that match condition
# ============================================
print("\n--- filter() ---")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Keep only even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Evens:", evens)


# ============================================
# sorted() - Return sorted copy
# ============================================
print("\n--- sorted() ---")

nums = [3, 1, 4, 1, 5, 9]
print("Original:", nums)
print("Sorted:", sorted(nums))
print("Reversed:", sorted(nums, reverse=True))

# Sort by custom key
words = ["banana", "pie", "apple"]
print("By length:", sorted(words, key=len))


# ============================================
# all() and any()
# ============================================
print("\n--- all() and any() ---")

# all() - True if ALL items are truthy
print("all([True, True]):", all([True, True, True]))   # True
print("all([True, False]):", all([True, False]))       # False

# any() - True if ANY item is truthy
print("any([False, True]):", any([False, False, True])) # True
print("any([False, False]):", any([False, False]))      # False


# ============================================
# range() - Generate sequence of numbers
# ============================================
print("\n--- range() ---")

print("range(5):", list(range(5)))          # [0, 1, 2, 3, 4]
print("range(2, 7):", list(range(2, 7)))    # [2, 3, 4, 5, 6]
print("range(0, 10, 2):", list(range(0, 10, 2)))  # [0, 2, 4, 6, 8]


# ============================================
# Other Useful Functions
# ============================================
print("\n--- Other ---")

print("abs(-5):", abs(-5))           # 5
print("round(3.7):", round(3.7))     # 4
print("round(3.14159, 2):", round(3.14159, 2))  # 3.14
print("pow(2, 3):", pow(2, 3))       # 8
print("divmod(17, 5):", divmod(17, 5))  # (3, 2) = quotient, remainder
