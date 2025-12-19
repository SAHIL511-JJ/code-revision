# Extras: String Methods
# =======================
# Useful string tricks not covered in main lessons.


text = "  Hello World  "

# Remove whitespace from both ends
print(text.strip())         # "Hello World"

# Convert case
print(text.lower())         # "  hello world  "
print(text.upper())         # "  HELLO WORLD  "

# Check contents
print("Hello" in text)      # True
print(text.startswith("  H"))  # True
print(text.endswith("  "))  # True

# Split and Join
sentence = "apple,banana,cherry"
fruits = sentence.split(",")  # ['apple', 'banana', 'cherry']
print(fruits)

back_together = "-".join(fruits)  # "apple-banana-cherry"
print(back_together)

# Replace
new_text = text.replace("World", "Python")
print(new_text)             # "  Hello Python  "

# Find length
print(len(text))            # 15 (includes spaces)
