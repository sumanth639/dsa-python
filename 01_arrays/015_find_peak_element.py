"""
#15  Find Peak Element   [Medium | Should]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/find-peak-element/
Problem  : Return the index of any peak element (strictly greater than its neighbours). Must be O(log n).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/015_find_peak_element.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: check every index: is it bigger than its left and right neighbour?
# Time: O(n)   Space: O(1)
def find_peak_brute(nums):
    n = len(nums)
    for i in range(n):
        left_ok = (i == 0) or nums[i] > nums[i - 1]
        right_ok = (i == n - 1) or nums[i] > nums[i + 1]
        if left_ok and right_ok:
            return i
    return -1


# ---------------- Approach 2: Optimal (Binary Search) ----------------
# Idea: if nums[mid] < nums[mid+1] we are going UPHILL, so a peak exists on the right.
#       Otherwise a peak exists at mid or on the left.
# Time: O(log n)   Space: O(1)
def find_peak_optimal(nums):
    low, high = 0, len(nums) - 1
    while low < high:
        mid = (low + high) // 2
        if nums[mid] < nums[mid + 1]:       # uphill -> go right
            low = mid + 1
        else:                               # downhill -> mid might be the peak
            high = mid
    return low


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 2, 1, 3, 5, 6, 4]            # a valid answer is 1 or 5
    print("Brute  :", nums[find_peak_brute(nums)] in (2, 6))
    print("Optimal:", nums[find_peak_optimal(nums)] in (2, 6))
