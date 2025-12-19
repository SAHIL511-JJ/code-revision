# Interview Problems: Medium
# ============================
# 10 medium difficulty interview problems with solutions.


# ============================================
# 1. Two Sum
# ============================================
def two_sum(nums, target):
    """Find two numbers that add up to target.
    Return their indices.
    """
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

print("1. Two Sum [2,7,11,15] target=9:", two_sum([2, 7, 11, 15], 9))  # [0, 1]


# ============================================
# 2. Remove Duplicates from List
# ============================================
def remove_duplicates(nums):
    """Remove duplicates while preserving order."""
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

print("2. Remove dups [1,2,2,3,1,4]:", remove_duplicates([1, 2, 2, 3, 1, 4]))


# ============================================
# 3. Anagram Check
# ============================================
def is_anagram(s1, s2):
    """Check if two strings are anagrams."""
    s1 = s1.lower().replace(" ", "")
    s2 = s2.lower().replace(" ", "")
    return sorted(s1) == sorted(s2)

print("3. Is 'listen' anagram of 'silent'?:", is_anagram("listen", "silent"))


# ============================================
# 4. Find Missing Number
# ============================================
def find_missing(nums, n):
    """Find missing number in range 1 to n."""
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum

print("4. Missing in [1,2,4,5,6] (n=6):", find_missing([1, 2, 4, 5, 6], 6))  # 3


# ============================================
# 5. Merge Two Sorted Lists
# ============================================
def merge_sorted(list1, list2):
    """Merge two sorted lists into one sorted list."""
    result = []
    i, j = 0, 0
    
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    
    # Add remaining elements
    result.extend(list1[i:])
    result.extend(list2[j:])
    return result

print("5. Merge [1,3,5] and [2,4,6]:", merge_sorted([1, 3, 5], [2, 4, 6]))


# ============================================
# 6. Valid Parentheses
# ============================================
def is_valid_parentheses(s):
    """Check if brackets are balanced. (), {}, []"""
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:  # Closing bracket
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:  # Opening bracket
            stack.append(char)
    
    return len(stack) == 0

print("6. Is '({[]})' valid?:", is_valid_parentheses("({[]})"))  # True
print("   Is '([)]' valid?:", is_valid_parentheses("([)]"))      # False


# ============================================
# 7. Find All Pairs with Sum
# ============================================
def find_pairs_with_sum(nums, target):
    """Find all unique pairs that sum to target."""
    seen = set()
    pairs = set()
    
    for num in nums:
        complement = target - num
        if complement in seen:
            pair = tuple(sorted([num, complement]))
            pairs.add(pair)
        seen.add(num)
    
    return list(pairs)

print("7. Pairs in [1,2,3,4,5] sum=6:", find_pairs_with_sum([1, 2, 3, 4, 5], 6))


# ============================================
# 8. Rotate Array
# ============================================
def rotate_array(nums, k):
    """Rotate array to the right by k steps."""
    n = len(nums)
    k = k % n  # Handle k > length
    return nums[-k:] + nums[:-k]

print("8. Rotate [1,2,3,4,5] by 2:", rotate_array([1, 2, 3, 4, 5], 2))


# ============================================
# 9. Longest Common Prefix
# ============================================
def longest_common_prefix(strs):
    """Find longest common prefix among strings."""
    if not strs:
        return ""
    
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

print("9. LCP of ['flower','flow','flight']:", 
      longest_common_prefix(["flower", "flow", "flight"]))  # "fl"


# ============================================
# 10. Group Anagrams
# ============================================
def group_anagrams(words):
    """Group words that are anagrams of each other."""
    groups = {}
    
    for word in words:
        key = tuple(sorted(word))  # Sorted letters as key
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    
    return list(groups.values())

print("10. Group anagrams:")
result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
for group in result:
    print(f"    {group}")
