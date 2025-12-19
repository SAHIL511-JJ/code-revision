# Lesson 9: Strings Deep Dive
# ============================
# Everything about strings: slicing, methods, formatting.


# ============================================
# PART 1: String Basics Recap
# ============================================
print("--- PART 1: Basics ---")

text = "Hello, Python!"

print("Length:", len(text))           # 14
print("First char:", text[0])         # H
print("Last char:", text[-1])         # !


# ============================================
# PART 2: Slicing (Getting Parts of Strings)
# ============================================
print("\n--- PART 2: Slicing ---")

# Syntax: string[start:end:step]
# start = where to begin (inclusive)
# end = where to stop (exclusive)
# step = how many to skip

word = "PYTHON"

print("First 3:", word[0:3])      # PYT
print("From 2 to end:", word[2:]) # THON
print("Up to 4:", word[:4])       # PYTH
print("Last 3:", word[-3:])       # HON
print("Every 2nd:", word[::2])    # PTO
print("Reversed:", word[::-1])    # NOHTYP  <-- Interview favorite!


# ============================================
# PART 3: String Methods
# ============================================
print("\n--- PART 3: Methods ---")

msg = "  Hello World  "

# Case changes
print(msg.lower())        # "  hello world  "
print(msg.upper())        # "  HELLO WORLD  "
print(msg.title())        # "  Hello World  "

# Whitespace removal
print(msg.strip())        # "Hello World"
print(msg.lstrip())       # "Hello World  "
print(msg.rstrip())       # "  Hello World"

# Find and Replace
print(msg.find("World"))  # 8 (index where it starts)
print(msg.replace("World", "Python"))  # "  Hello Python  "

# Check content
print("Hello" in msg)     # True
print(msg.startswith("  H"))  # True
print(msg.isdigit())      # False
print("123".isdigit())    # True


# ============================================
# PART 4: Split and Join
# ============================================
print("\n--- PART 4: Split & Join ---")

# Split: String -> List
csv = "apple,banana,cherry"
fruits = csv.split(",")
print(fruits)             # ['apple', 'banana', 'cherry']

sentence = "Python is awesome"
words = sentence.split()  # Splits by space by default
print(words)              # ['Python', 'is', 'awesome']

# Join: List -> String
joined = "-".join(fruits)
print(joined)             # "apple-banana-cherry"


# ============================================
# PART 5: String Formatting (3 Ways)
# ============================================
print("\n--- PART 5: Formatting ---")

name = "Sahil"
age = 20

# Method 1: Concatenation (old, clumsy)
print("Hi, " + name + ". You are " + str(age))

# Method 2: .format() (older)
print("Hi, {}. You are {}".format(name, age))

# Method 3: f-strings (BEST - Python 3.6+)
print(f"Hi, {name}. You are {age}")

# f-string tricks
price = 19.5
print(f"Price: {price:.2f}")       # Price: 19.50 (2 decimals)
print(f"Padded: {age:05d}")        # Padded: 00020 (5 digits)
