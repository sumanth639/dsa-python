"""
#21  Remove Duplicates from Sorted Array   [Easy | Must]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Problem  : Remove duplicates from a sorted array in-place and return the new length k.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/021_remove_duplicates_from_sorted_array.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: put values in a set (removes duplicates), sort it, write back.
# Time: O(n log n)   Space: O(n)
def remove_duplicates_brute(nums):
    unique = sorted(set(nums))
    for i in range(len(unique)):
        nums[i] = unique[i]
    return len(unique)


# ---------------- Approach 2: Optimal (Two Pointers) ----------------
# Idea: the array is sorted, so duplicates sit next to each other.
#       'write' is the end of the unique part; copy a value only when it is new.
# Time: O(n)   Space: O(1)
def remove_duplicates_optimal(nums):
    if not nums:
        return 0
    write = 1                               # nums[0] is always unique
    for read in range(1, len(nums)):
        if nums[read] != nums[read - 1]:    # a new value appeared
            nums[write] = nums[read]
            write += 1
    return write


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]   # expected 5 -> [0, 1, 2, 3, 4]
    a = nums[:]; k = remove_duplicates_brute(a)
    print("Brute  :", k, a[:k])
    b = nums[:]; k = remove_duplicates_optimal(b)
    print("Optimal:", k, b[:k])
