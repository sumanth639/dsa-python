"""
#39  Maximum Subarray (Kadane)   [Medium | Must]
Category : Arrays  ->  Prefix Sum / Kadane
Link     : https://leetcode.com/problems/maximum-subarray/
Problem  : Find the contiguous subarray with the largest sum and return that sum.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/039_maximum_subarray_kadane.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: compute the sum of every possible subarray.
# Time: O(n^2)   Space: O(1)
def max_subarray_brute(nums):
    best = float("-inf")
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best


# ---------------- Approach 2: Optimal (Kadane's Algorithm) ----------------
# Idea: at each number choose: extend the previous subarray, or start fresh here.
#       If the running sum is negative it only hurts, so restart.
# Time: O(n)   Space: O(1)
def max_subarray_optimal(nums):
    current = nums[0]                       # best sum of a subarray ENDING here
    best = nums[0]                          # best sum seen anywhere
    for num in nums[1:]:
        current = max(num, current + num)   # start fresh vs extend
        best = max(best, current)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]  # expected 6  ([4, -1, 2, 1])
    print("Brute  :", max_subarray_brute(nums))
    print("Optimal:", max_subarray_optimal(nums))
