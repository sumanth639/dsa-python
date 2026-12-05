"""
#26  Sort Colors (Dutch Flag)   [Medium | Must]
Category : Arrays  ->  Two Pointers
Link     : https://leetcode.com/problems/sort-colors/
Problem  : Sort an array containing only 0, 1 and 2 in-place (no library sort).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/026_sort_colors_dutch_flag.py
"""

# ---------------- Approach 1: Brute Force (Counting) ----------------
# Idea: count how many 0s, 1s and 2s there are, then overwrite the array.
# Time: O(n) - two passes   Space: O(1)
def sort_colors_brute(nums):
    count = [0, 0, 0]
    for x in nums:
        count[x] += 1
    index = 0
    for color in range(3):
        for _ in range(count[color]):
            nums[index] = color
            index += 1
    return nums


# ---------------- Approach 2: Optimal (Dutch National Flag, one pass) ----------------
# Idea: three zones: [0..low-1] = 0s, [low..mid-1] = 1s, [high+1..] = 2s.
#       'mid' scans the unknown zone and swaps each value to its zone.
# Time: O(n) - one pass   Space: O(1)
def sort_colors_optimal(nums):
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:                               # it is a 2 -> send it to the end
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1                       # do NOT move mid: the swapped value is unchecked
    return nums


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [2, 0, 2, 1, 1, 0]               # expected [0, 0, 1, 1, 2, 2]
    print("Brute  :", sort_colors_brute(nums[:]))
    print("Optimal:", sort_colors_optimal(nums[:]))
