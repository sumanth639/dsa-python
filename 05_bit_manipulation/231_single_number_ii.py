"""
#231  Single Number II   [Medium | Should]
Category : Bit Manipulation  ->  Bit Tricks
Link     : https://leetcode.com/problems/single-number-ii/
Problem  : Every number appears THREE times except one that appears once. Find the single one.

How to run (open a terminal inside the "python" folder):
    python3 05_bit_manipulation/231_single_number_ii.py
"""

# ---------------- Approach 1: Brute Force (count with a dictionary) ----------------
# Idea: count how many times each number appears; return the one with count 1.
# Time: O(n)   Space: O(n)
def single_number_ii_brute(nums):
    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1
    for num, c in count.items():
        if c == 1:
            return num
    return -1


# ---------------- Approach 2: Optimal (bit counting, O(1) memory) ----------------
# Idea: for each of the 32 bit positions, add up that bit over all numbers. Numbers that
#       appear 3 times contribute a multiple of 3, so (sum % 3) is the bit of the single number.
# Time: O(32 * n)   Space: O(1)
def single_number_ii_optimal(nums):
    result = 0
    for bit in range(32):
        total = 0
        for num in nums:
            total += (num >> bit) & 1       # the bit at position 'bit'
        if total % 3 == 1:
            result |= 1 << bit
    if result >= 2 ** 31:                   # the sign bit is set -> it is a negative number
        result -= 2 ** 32
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([2, 2, 3, 2], [0, 1, 0, 1, 0, 1, 99], [-2, -2, 1, 1, -3, 1, -3, -3, -4, -2]):   # expected 3, 99, -4
        print("Brute  :", single_number_ii_brute(nums))
        print("Optimal:", single_number_ii_optimal(nums))
