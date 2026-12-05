"""
#10  Binary Search   [Easy | Must]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/binary-search/
Problem  : Given a sorted array, return the index of target or -1 if it is not present.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/010_binary_search.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: walk through the array one by one (linear search).
# Time: O(n)   Space: O(1)
def binary_search_brute(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


# ---------------- Approach 2: Optimal (Binary Search) ----------------
# Idea: the array is sorted, so look at the middle and throw away half each time.
# Time: O(log n)   Space: O(1)
def binary_search_optimal(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:            # target is in the right half
            low = mid + 1
        else:                               # target is in the left half
            high = mid - 1
    return -1


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, target = [-1, 0, 3, 5, 9, 12], 9  # expected 4
    print("Brute  :", binary_search_brute(nums, target))
    print("Optimal:", binary_search_optimal(nums, target))
