"""
#14  Find First and Last Position of Element   [Medium | Should]
Category : Arrays  ->  Searching (Binary Search)
Link     : https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
Problem  : In a sorted array return the first and last index of target, or [-1, -1].

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/014_find_first_and_last_position_of_element.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: scan the array; remember the first and the last place we see target.
# Time: O(n)   Space: O(1)
def search_range_brute(nums, target):
    first, last = -1, -1
    for i in range(len(nums)):
        if nums[i] == target:
            if first == -1:
                first = i
            last = i
    return [first, last]


# ---------------- Approach 2: Optimal (two Binary Searches) ----------------
# Idea: run binary search twice - once biased to the LEFT (first position)
#       and once biased to the RIGHT (last position).
# Time: O(log n)   Space: O(1)
def search_range_optimal(nums, target):
    def find_bound(go_left):
        low, high = 0, len(nums) - 1
        answer = -1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                answer = mid                # found one - but keep looking further
                if go_left:
                    high = mid - 1          # look for an earlier one
                else:
                    low = mid + 1           # look for a later one
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return answer

    return [find_bound(True), find_bound(False)]


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [5, 7, 7, 8, 8, 10]
    for target in (8, 6):                   # expected [3, 4], [-1, -1]
        print("Brute  :", search_range_brute(nums, target))
        print("Optimal:", search_range_optimal(nums, target))
