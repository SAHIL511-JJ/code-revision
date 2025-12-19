# Lesson 10: File Handling
# =========================
# Read from and write to files on your computer.


# ============================================
# PART 1: Writing to a File
# ============================================
print("--- PART 1: Writing ---")

# 'w' = write mode (creates file, overwrites if exists)
file = open("test.txt", "w")
file.write("Hello, this is line 1.\n")
file.write("This is line 2.\n")
file.close()

print("File created: test.txt")


# ============================================
# PART 2: Reading a File
# ============================================
print("\n--- PART 2: Reading ---")

# 'r' = read mode (default)
file = open("test.txt", "r")
content = file.read()  # Reads entire file as one string
file.close()

print("File contents:")
print(content)


# ============================================
# PART 3: The 'with' Statement (Best Practice)
# ============================================
print("--- PART 3: Using 'with' ---")

# 'with' automatically closes the file, even if there's an error
# This is the RECOMMENDED way!

with open("test.txt", "r") as file:
    content = file.read()
    print(content)

# file is automatically closed here


# ============================================
# PART 4: Reading Line by Line
# ============================================
print("--- PART 4: Line by Line ---")

with open("test.txt", "r") as file:
    for line in file:
        print("Line:", line.strip())  # strip() removes the \n


# ============================================
# PART 5: Appending to a File
# ============================================
print("\n--- PART 5: Appending ---")

# 'a' = append mode (adds to end, doesn't overwrite)
with open("test.txt", "a") as file:
    file.write("This is a new line added!\n")

print("Appended new line to test.txt")

# Read again to verify
with open("test.txt", "r") as file:
    print(file.read())


# ============================================
# PART 6: File Modes Cheat Sheet
# ============================================
# 'r'  = Read (default)
# 'w'  = Write (overwrites!)
# 'a'  = Append (adds to end)
# 'x'  = Create (fails if file exists)
# 'r+' = Read and Write
# 'b'  = Binary mode (e.g., 'rb', 'wb' for images)
