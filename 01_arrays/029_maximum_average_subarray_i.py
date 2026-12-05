"""
#29  Maximum Average Subarray I   [Easy | Must]
Category : Arrays  ->  Sliding Window
Link     : https://leetcode.com/problems/maximum-average-subarray-i/
Problem  : Find the contiguous subarray of length k with the highest average; return that average.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/029_maximum_average_subarray_i.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for every window of size k, add up its k numbers from scratch.
# Time: O(n * k)   Space: O(1)
def find_max_average_brute(nums, k):
    best = float("-inf")
    for start in range(len(nums) - k + 1):
        window_sum = 0
        for i in range(start, start + k):
            window_sum += nums[i]
        best = max(best, window_sum / k)
    return best


# ---------------- Approach 2: Optimal (Sliding Window) ----------------
# Idea: slide the window one step: add the new right element, subtract the old left one.
# Time: O(n)   Space: O(1)
def find_max_average_optimal(nums, k):
    window_sum = sum(nums[:k])              # first window
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k] # slide: add new, remove old
        best = max(best, window_sum)
    return best / k


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [1, 12, -5, -6, 50, 3], 4     # expected 12.75
    print("Brute  :", find_max_average_brute(nums, k))
    print("Optimal:", find_max_average_optimal(nums, k))
