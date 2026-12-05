"""
#31  Minimum Size Subarray Sum   [Medium | Must]
Category : Arrays  ->  Sliding Window
Link     : https://leetcode.com/problems/minimum-size-subarray-sum/
Problem  : Return the minimal length of a contiguous subarray whose sum is >= target (0 if none).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/031_minimum_size_subarray_sum.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every start index keep extending until the sum reaches target.
# Time: O(n^2)   Space: O(1)
def min_subarray_len_brute(target, nums):
    best = float("inf")
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            if total >= target:
                best = min(best, end - start + 1)
                break                       # longer windows from this start are useless
    return 0 if best == float("inf") else best


# ---------------- Approach 2: Optimal (Variable Sliding Window) ----------------
# Idea: grow the window on the right. While the sum is big enough, record the
#       length and shrink from the left to try to make it smaller.
# Time: O(n)   Space: O(1)
def min_subarray_len_optimal(target, nums):
    best = float("inf")
    left = 0
    total = 0
    for right in range(len(nums)):
        total += nums[right]                # expand
        while total >= target:              # valid -> try to shrink
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == float("inf") else best


# ---------------- Test ----------------
if __name__ == "__main__":
    target, nums = 7, [2, 3, 1, 2, 4, 3]    # expected 2  ([4, 3])
    print("Brute  :", min_subarray_len_brute(target, nums))
    print("Optimal:", min_subarray_len_optimal(target, nums))
