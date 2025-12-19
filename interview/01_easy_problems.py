# Interview Problems: Easy
# ==========================
# 10 common easy interview problems with solutions.


# ============================================
# 1. Reverse a String
# ============================================
def reverse_string(s):
    """Reverse a string."""
    return s[::-1]

print("1. Reverse 'hello':", reverse_string("hello"))  # olleh


# ============================================
# 2. Check Palindrome
# ============================================
def is_palindrome(s):
    """Check if string reads same forwards and backwards."""
    s = s.lower().replace(" ", "")
    return s == s[::-1]

print("2. Is 'racecar' palindrome?:", is_palindrome("racecar"))  # True


# ============================================
# 3. Find Maximum in List
# ============================================
def find_max(nums):
    """Find the largest number without using max()."""
    if not nums:
        return None
    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return largest

print("3. Max of [3, 7, 2, 8, 1]:", find_max([3, 7, 2, 8, 1]))  # 8


# ============================================
# 4. Count Vowels
# ============================================
def count_vowels(s):
    """Count number of vowels in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count

print("4. Vowels in 'hello world':", count_vowels("hello world"))  # 3


# ============================================
# 5. Factorial
# ============================================
def factorial(n):
    """Calculate n! (n factorial)."""
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print("5. Factorial of 5:", factorial(5))  # 120


# ============================================
# 6. Sum of Digits
# ============================================
def sum_of_digits(n):
    """Sum all digits of a number."""
    total = 0
    n = abs(n)  # Handle negative
    while n > 0:
        total += n % 10
        n //= 10
    return total

print("6. Sum of digits of 12345:", sum_of_digits(12345))  # 15


# ============================================
# 7. Check Prime Number
# ============================================
def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print("7. Is 17 prime?:", is_prime(17))  # True
print("   Is 18 prime?:", is_prime(18))  # False


# ============================================
# 8. Reverse a List
# ============================================
def reverse_list(lst):
    """Reverse a list without using reverse()."""
    result = []
    for i in range(len(lst) - 1, -1, -1):
        result.append(lst[i])
    return result

print("8. Reverse [1,2,3,4,5]:", reverse_list([1, 2, 3, 4, 5]))


# ============================================
# 9. Find Second Largest
# ============================================
def second_largest(nums):
    """Find the second largest number."""
    if len(nums) < 2:
        return None
    unique = list(set(nums))  # Remove duplicates
    unique.sort()
    return unique[-2] if len(unique) >= 2 else None

print("9. Second largest [5,2,8,1,9]:", second_largest([5, 2, 8, 1, 9]))  # 8


# ============================================
# 10. FizzBuzz
# ============================================
def fizzbuzz(n):
    """Print 1 to n, but:
    - Print 'Fizz' for multiples of 3
    - Print 'Buzz' for multiples of 5
    - Print 'FizzBuzz' for multiples of both
    """
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

print("10. FizzBuzz(15):", fizzbuzz(15))
