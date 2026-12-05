"""
#47  Kth Largest Element in an Array (QuickSelect)   [Medium | Must]
Category : Arrays  ->  Sorting & Intervals
Link     : https://leetcode.com/problems/kth-largest-element-in-an-array/
Problem  : Find the kth largest element in an unsorted array.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/047_kth_largest_element_in_an_array_quickselect.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: sort the array descending; the answer is at index k-1.
# Time: O(n log n)   Space: O(1)
def find_kth_largest_brute(nums, k):
    nums = sorted(nums, reverse=True)
    return nums[k - 1]


# ---------------- Approach 2: Optimal (QuickSelect) ----------------
# Idea: like quicksort, but only go into the ONE side that contains the answer.
#       Partition around a pivot; if the pivot lands at the target index we are done.
# Time: O(n) average   Space: O(1)
import random


def find_kth_largest_optimal(nums, k):
    target = len(nums) - k                  # kth largest = element at this index when sorted ascending
    low, high = 0, len(nums) - 1
    while True:
        # move a random pivot to the end (random avoids the worst case)
        pivot_index = random.randint(low, high)
        nums[pivot_index], nums[high] = nums[high], nums[pivot_index]
        pivot = nums[high]
        store = low                         # everything before 'store' is < pivot
        for i in range(low, high):
            if nums[i] < pivot:
                nums[i], nums[store] = nums[store], nums[i]
                store += 1
        nums[store], nums[high] = nums[high], nums[store]   # put pivot in its final place

        if store == target:
            return nums[store]
        elif store < target:
            low = store + 1                 # answer is on the right side
        else:
            high = store - 1                # answer is on the left side


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, k = [3, 2, 1, 5, 6, 4], 2         # expected 5
    print("Brute  :", find_kth_largest_brute(nums[:], k))
    print("Optimal:", find_kth_largest_optimal(nums[:], k))
