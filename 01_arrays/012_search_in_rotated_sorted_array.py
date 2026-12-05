"""
#12  Search in Rotated Sorted Array   [Medium | Must]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/search-in-rotated-sorted-array/
Problem  : Search target in a sorted array that was rotated at an unknown pivot. Return its index or -1.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/012_search_in_rotated_sorted_array.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: linear search.
# Time: O(n)   Space: O(1)
def search_rotated_brute(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


# ---------------- Approach 2: Optimal (Modified Binary Search) ----------------
# Idea: in a rotated array, at least ONE half (left or right of mid) is always sorted.
#       Find the sorted half, check if target lies inside it, and discard the other half.
# Time: O(log n)   Space: O(1)
def search_rotated_optimal(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[low] <= nums[mid]:          # left half is sorted
            if nums[low] <= target < nums[mid]:
                high = mid - 1              # target is inside the sorted left half
            else:
                low = mid + 1
        else:                               # right half is sorted
            if nums[mid] < target <= nums[high]:
                low = mid + 1               # target is inside the sorted right half
            else:
                high = mid - 1
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [4, 5, 6, 7, 0, 1, 2]
    for target in (0, 3):                   # expected 4, -1
        print("Brute  :", search_rotated_brute(nums, target))
        print("Optimal:", search_rotated_optimal(nums, target))
