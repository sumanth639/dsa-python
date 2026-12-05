"""
#2  Contains Duplicate   [Easy | Must]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/contains-duplicate/
Problem  : Return True if any value appears at least twice in the array.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/002_contains_duplicate.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: compare every pair of elements.
# Time: O(n^2)   Space: O(1)
def contains_duplicate_brute(nums):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                return True
    return False


# ---------------- Approach 2: Optimal (Set) ----------------
# Idea: a set remembers what we have seen. If we meet a value again -> duplicate.
# Time: O(n)   Space: O(n)
def contains_duplicate_optimal(nums):
    seen = set()
    for num in nums:
        if num in seen:                     # seen before -> duplicate found
            return True
        seen.add(num)
    return False


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 2, 3, 1]                     # expected True
    print("Brute  :", contains_duplicate_brute(nums))
    print("Optimal:", contains_duplicate_optimal(nums))
    nums = [1, 2, 3, 4]                     # expected False
    print("Brute  :", contains_duplicate_brute(nums))
    print("Optimal:", contains_duplicate_optimal(nums))
