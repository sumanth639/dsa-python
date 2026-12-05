"""
#34  Sliding Window Maximum   [Hard | Stretch]
Category : Arrays  ->  Sliding Window
Link     : https://leetcode.com/problems/sliding-window-maximum/
Problem  : For every window of size k, return the maximum value in that window.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/034_sliding_window_maximum.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: for each window, call max() over its k elements.
# Time: O(n * k)   Space: O(1) (ignoring output)
def max_sliding_window_brute(nums, k):
    result = []
    for start in range(len(nums) - k + 1):
        result.append(max(nums[start:start + k]))
    return result


# ---------------- Approach 2: Optimal (Monotonic Deque) ----------------
# Idea: keep a deque of INDICES whose values are in decreasing order.
#       The front is always the maximum of the current window.
#       Drop indices that left the window (front) or are smaller than the new value (back).
# Time: O(n)   Space: O(k)
from collections import deque


def max_sliding_window_optimal(nums, k):
    dq = deque()                            # stores indices, values decreasing
    result = []
    for i, value in enumerate(nums):
        while dq and dq[0] <= i - k:        # front index is outside the window
            dq.popleft()
        while dq and nums[dq[-1]] < value:  # smaller values can never be the max again
            dq.pop()
        dq.append(i)
        if i >= k - 1:                      # first full window reached
            result.append(nums[dq[0]])
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [1, 3, -1, -3, 5, 3, 6, 7], 3     # expected [3, 3, 5, 5, 6, 7]
    print("Brute  :", max_sliding_window_brute(nums, k))
    print("Optimal:", max_sliding_window_optimal(nums, k))
