"""
#38  Find Pivot Index   [Easy | Must]
Category : Arrays  ->  Prefix Sum / Kadane
Link     : https://leetcode.com/problems/find-pivot-index/
Problem  : Find the leftmost index where the sum on its left equals the sum on its right (else -1).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/038_find_pivot_index.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every index compute the left sum and the right sum from scratch.
# Time: O(n^2)   Space: O(1)
def pivot_index_brute(nums):
    n = len(nums)
    for i in range(n):
        left_sum = sum(nums[:i])
        right_sum = sum(nums[i + 1:])
        if left_sum == right_sum:
            return i
    return -1


# ---------------- Approach 2: Optimal (Prefix Sum) ----------------
# Idea: know the total. At index i: right sum = total - left sum - nums[i].
#       Keep left sum updated as we move forward.
# Time: O(n)   Space: O(1)
def pivot_index_optimal(nums):
    total = sum(nums)
    left_sum = 0
    for i, num in enumerate(nums):
        if left_sum == total - left_sum - num:   # left == right
            return i
        left_sum += num
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 7, 3, 6, 5, 6]               # expected 3
    print("Brute  :", pivot_index_brute(nums))
    print("Optimal:", pivot_index_optimal(nums))
