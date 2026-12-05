"""
#13  Find Minimum in Rotated Sorted Array   [Medium | Must]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
Problem  : Find the minimum element of a rotated sorted array (no duplicates).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/013_find_minimum_in_rotated_sorted_array.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: look at every element and keep the smallest.
# Time: O(n)   Space: O(1)
def find_min_brute(nums):
    smallest = nums[0]
    for num in nums:
        if num < smallest:
            smallest = num
    return smallest


# ---------------- Approach 2: Optimal (Binary Search) ----------------
# Idea: compare mid with the RIGHT end.
#       If nums[mid] > nums[high] the minimum is to the right of mid.
#       Otherwise the minimum is at mid or to its left.
# Time: O(log n)   Space: O(1)
def find_min_optimal(nums):
    low, high = 0, len(nums) - 1
    while low < high:
        mid = (low + high) // 2
        if nums[mid] > nums[high]:          # drop point is on the right
            low = mid + 1
        else:                               # mid could still be the minimum
            high = mid
    return nums[low]


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [3, 4, 5, 1, 2]                  # expected 1
    print("Brute  :", find_min_brute(nums))
    print("Optimal:", find_min_optimal(nums))
