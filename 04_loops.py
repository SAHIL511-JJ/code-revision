# Lesson 4: Loops (Iteration)

# 1. The `for` Loop and `range()`
# Used when you know how many times to repeat something.
print("--- Counting to 5 ---")
# range(start, stop) - stop is EXCLUSIVE (count up to but not including)
for i in range(1, 6):
    print(f"Number: {i}")

print("\n--- Counting by 2s ---")
# range(start, stop, step)
for i in range(0, 11, 2):
    print(f"Even number: {i}")

# 2. The `while` Loop
# Used when you want to repeat AS LONG AS a condition is true.
print("\n--- Countdown ---")
count = 5
while count > 0:
    print(f"Counting down... {count}")
    count = count - 1  # Important: Change the variable to avoid INFINITE LOOPS!
print("Blastoff!")

# 3. Control Statements: break and continue
print("\n--- Break and Continue ---")
print("Searching for number 7 in range 1-10...")

for i in range(1, 11):
    if i == 5:
        print("Skipping 5 (continue)")
        continue  # Skips the rest of this loop iteration
    
    if i == 7:
        print("Found 7! Stopping (break)")
        break     # Exits the loop entirely
    
    print(i)

# 4. Interactive Practice
print("\n--- Interactive Sum ---")
print("Enter numbers to add them up. Enter 0 to stop.")
total = 0

while True:  # Infinite loop, broken by 'break'
    num = int(input("Number: "))
    if num == 0:
        break
    total += num

print(f"Final Total: {total}")
