"""
#3  Single Number   [Easy | Must]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/single-number/
Problem  : Every number appears twice except one. Find that single number.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/003_single_number.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for each number, count how many times it appears. The one with count 1 wins.
# Time: O(n^2)   Space: O(1)
def single_number_brute(nums):
    for num in nums:
        if nums.count(num) == 1:            # count() scans the whole list
            return num
    return -1


# ---------------- Approach 2: Optimal (XOR trick) ----------------
# Idea: a ^ a = 0 and a ^ 0 = a. XOR-ing everything cancels the pairs,
#       leaving only the single number.
# Time: O(n)   Space: O(1)
def single_number_optimal(nums):
    result = 0
    for num in nums:
        result ^= num                       # pairs cancel out
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [4, 1, 2, 1, 2]                  # expected 4
    print("Brute  :", single_number_brute(nums))
    print("Optimal:", single_number_optimal(nums))
