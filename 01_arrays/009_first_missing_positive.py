"""
#9  First Missing Positive   [Hard | Stretch]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/first-missing-positive/
Problem  : Find the smallest missing positive integer in an unsorted array, in O(n) time and O(1) extra space.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/009_first_missing_positive.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: test 1, 2, 3, ... and return the first number that is not in the list.
# Time: O(n^2)   Space: O(1)
def first_missing_positive_brute(nums):
    candidate = 1
    while candidate in nums:                # list lookup scans everything
        candidate += 1
    return candidate


# ---------------- Approach 2: Optimal (Cyclic Sort / put each number at its home) ----------------
# Idea: the answer is in 1..n+1. Place every value v (1..n) at index v-1 by swapping.
#       After that, the first index i where nums[i] != i+1 gives the answer i+1.
# Time: O(n)   Space: O(1)
def first_missing_positive_optimal(nums):
    n = len(nums)
    for i in range(n):
        # keep swapping until nums[i] is out of range or already in its home
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            home = nums[i] - 1
            nums[i], nums[home] = nums[home], nums[i]
    for i in range(n):
        if nums[i] != i + 1:                # first slot with the wrong number
            return i + 1
    return n + 1


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [3, 4, -1, 1]                    # expected 2
    print("Brute  :", first_missing_positive_brute(nums[:]))
    print("Optimal:", first_missing_positive_optimal(nums[:]))
