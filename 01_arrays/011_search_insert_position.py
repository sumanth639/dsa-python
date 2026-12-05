"""
#11  Search Insert Position   [Easy | Must]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/search-insert-position/
Problem  : In a sorted array return the index of target, or the index where it would be inserted.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/011_search_insert_position.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: scan left to right; the first element >= target is the answer.
# Time: O(n)   Space: O(1)
def search_insert_brute(nums, target):
    for i in range(len(nums)):
        if nums[i] >= target:
            return i
    return len(nums)                        # target is bigger than everything


# ---------------- Approach 2: Optimal (Binary Search) ----------------
# Idea: normal binary search. If target is missing, 'low' ends exactly
#       at the position where it should be inserted.
# Time: O(log n)   Space: O(1)
def search_insert_optimal(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return low


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 3, 5, 6]
    for target in (5, 2, 7):                # expected 2, 1, 4
        print("Brute  :", search_insert_brute(nums, target))
        print("Optimal:", search_insert_optimal(nums, target))
