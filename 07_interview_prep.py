# Lesson 7: Interview Algorithms
# These are classic questions asked in 90% of beginner interviews.

# 1. Fibonacci Sequence
# 0, 1, 1, 2, 3, 5, 8...
# Each number is the sum of the two preceding ones.
def print_fibonacci(n):
    print("\n--- Fibonacci (First", n, "numbers) ---")
    a, b = 0, 1
    # We want to print 'n' numbers.
    for _ in range(n):
        print(a, end=" ")  # end=" " keeps it on the same line
        # Logic: Move 'b' to 'a', and 'a+b' to 'b'
        a, b = b, a + b
    print() # New line after the loop

# 2. Check Palindrome
# A word that reads the same backward as forward (e.g., "madam", "racecar").
def is_palindrome(word):
    print("\n--- Checking Palindrome:", word, "---")
    # Clean the word: lowercase it
    clean_word = word.lower()
    
    # [::-1] is a Python trick to reverse a string
    reversed_word = clean_word[::-1]
    
    if clean_word == reversed_word:
        print("YES! It is a palindrome.")
        return True
    else:
        print("NO. It is not a palindrome.")
        return False

# 3. Armstrong Number
# A number where the sum of its digits raised to the power of the number of digits equals the number itself.
# Example: 153 (3 digits) -> 1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153
def is_armstrong(number):
    print("\n--- Checking Armstrong:", number, "---")
    # 1. Convert to string to count digits easily
    str_num = str(number)
    num_digits = len(str_num)
    
    total = 0
    temp_num = number
    
    # 2. Loop through digits using math (standard interview way)
    # Alternatively, you could loop through the string characters.
    while temp_num > 0:
        digit = temp_num % 10          # Get last digit (e.g., 153 % 10 = 3)
        total += digit ** num_digits   # Add digit^power to total
        temp_num = temp_num // 10      # Remove last digit (e.g., 153 // 10 = 15)
        
    if total == number:
        print("YES!", number, "is an Armstrong number.")
    else:
        print("NO.", number, "is NOT (Sum was", str(total) + ").")

# --- verify execution ---
# Let's run them to test!

print_fibonacci(10)

is_palindrome("Racecar")
is_palindrome("Python")

is_armstrong(153)
is_armstrong(370) # Also an Armstrong number (3^3 + 7^3 + 0^3 = 27 + 343 + 0 = 370)
is_armstrong(123)
