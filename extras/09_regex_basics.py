# Extras: Regular Expressions (Regex)
# ====================================
# Pattern matching for strings. Powerful but takes practice!


import re  # Built-in regex module


# ============================================
# PART 1: Basic Matching
# ============================================
print("--- PART 1: Basic Matching ---")

text = "Hello, my email is test@example.com"

# search() - Find first match
match = re.search("email", text)
if match:
    print(f"Found '{match.group()}' at position {match.start()}")

# findall() - Find all matches
text2 = "cat bat rat sat"
matches = re.findall(".at", text2)  # . = any character
print("Matches:", matches)  # ['cat', 'bat', 'rat', 'sat']


# ============================================
# PART 2: Special Characters
# ============================================
print("\n--- PART 2: Special Characters ---")

# .     Any character (except newline)
# ^     Start of string
# $     End of string
# *     0 or more
# +     1 or more
# ?     0 or 1
# []    Character set [abc] = a, b, or c
# [^]   NOT in set [^abc] = not a, b, or c
# \d    Digit [0-9]
# \w    Word character [a-zA-Z0-9_]
# \s    Whitespace
# {n}   Exactly n times
# {n,m} Between n and m times

# Examples
print(re.findall(r"\d+", "I have 2 cats and 3 dogs"))  # ['2', '3']
print(re.findall(r"\w+", "Hello World"))  # ['Hello', 'World']


# ============================================
# PART 3: Practical Examples
# ============================================
print("\n--- PART 3: Practical Examples ---")

# 1. Validate email (simple version)
def is_valid_email(email):
    pattern = r"^\w+@\w+\.\w+$"
    return re.match(pattern, email) is not None

print("test@example.com:", is_valid_email("test@example.com"))  # True
print("invalid-email:", is_valid_email("invalid-email"))        # False


# 2. Find all phone numbers
text = "Call me at 123-456-7890 or 987-654-3210"
phones = re.findall(r"\d{3}-\d{3}-\d{4}", text)
print("Phone numbers:", phones)


# 3. Extract numbers from string
text = "The price is $45.99 and quantity is 3"
numbers = re.findall(r"\d+\.?\d*", text)
print("Numbers:", numbers)  # ['45.99', '3']


# ============================================
# PART 4: Search, Match, Sub
# ============================================
print("\n--- PART 4: Functions ---")

text = "Hello World Hello Python"

# search() - First match anywhere
result = re.search(r"World", text)
print("Search:", result.group() if result else "Not found")

# match() - Match at START only
result = re.match(r"Hello", text)
print("Match:", result.group() if result else "Not found")

# sub() - Replace pattern
new_text = re.sub(r"Hello", "Hi", text)
print("Sub:", new_text)

# split() - Split by pattern
parts = re.split(r"\s+", text)  # Split by whitespace
print("Split:", parts)


# ============================================
# PART 5: Groups
# ============================================
print("\n--- PART 5: Groups ---")

# Parentheses create groups for extraction

date = "2024-12-19"
match = re.match(r"(\d{4})-(\d{2})-(\d{2})", date)

if match:
    print("Full match:", match.group(0))
    print("Year:", match.group(1))
    print("Month:", match.group(2))
    print("Day:", match.group(3))
    print("All groups:", match.groups())
