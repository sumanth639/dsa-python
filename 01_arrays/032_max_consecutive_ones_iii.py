"""
#32  Max Consecutive Ones III   [Medium | Should]
Category : Arrays  ->  Sliding Window
Link     : https://leetcode.com/problems/max-consecutive-ones-iii/
Problem  : Binary array: you may flip at most k zeros to 1. Return the longest run of consecutive 1s.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/032_max_consecutive_ones_iii.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: from every start index extend right, counting zeros; stop when zeros > k.
# Time: O(n^2)   Space: O(1)
def longest_ones_brute(nums, k):
    best = 0
    for start in range(len(nums)):
        zeros = 0
        for end in range(start, len(nums)):
            if nums[end] == 0:
                zeros += 1
            if zeros > k:                   # flipped too many zeros
                break
            best = max(best, end - start + 1)
    return best


# ---------------- Approach 2: Optimal (Variable Sliding Window) ----------------
# Idea: keep a window containing at most k zeros. If it has more, shrink from the left.
# Time: O(n)   Space: O(1)
def longest_ones_optimal(nums, k):
    best = 0
    left = 0
    zeros = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        while zeros > k:                    # window is invalid -> shrink
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2     # expected 6
    print("Brute  :", longest_ones_brute(nums, k))
    print("Optimal:", longest_ones_optimal(nums, k))
