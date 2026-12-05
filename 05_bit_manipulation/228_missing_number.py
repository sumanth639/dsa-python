"""
#228  Missing Number   [Easy | Must]
Category : Bit Manipulation  ->  Bit Tricks
Link     : https://leetcode.com/problems/missing-number/
Problem  : nums holds n distinct numbers from 0..n. Find the one number missing from the range.

How to run (open a terminal inside the "python" folder):
    python3 05_bit_manipulation/228_missing_number.py
"""

# ---------------- Approach 1: Brute Force (check every number with 'in') ----------------
# Idea: for every value 0..n, check whether it exists in the list.
# Time: O(n^2)   Space: O(1)
def missing_number_brute(nums):
    for value in range(len(nums) + 1):
        if value not in nums:               # 'in' scans the list
            return value
    return -1


# ---------------- Approach 2: Optimal (XOR of indexes and values) ----------------
# Idea: XOR all numbers 0..n together with all numbers in the array. Every number that
#       appears twice cancels out (a ^ a = 0), leaving only the missing one.
# Time: O(n)   Space: O(1)
def missing_number_optimal(nums):
    result = len(nums)                      # start with n (it has no matching index)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([3, 0, 1], [0, 1], [9, 6, 4, 2, 3, 5, 7, 0, 1]):       # expected 2, 2, 8
        print("Brute  :", missing_number_brute(nums))
        print("Optimal:", missing_number_optimal(nums))
