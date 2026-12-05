"""
#95  Find the Duplicate Number   [Medium | Must]
Category : Linked List  ->  Fast & Slow Pointers
Link     : https://leetcode.com/problems/find-the-duplicate-number/
Problem  : Array of n+1 numbers in range [1, n] has exactly one repeated number. Find it without modifying the array.

How to run (open a terminal inside the "python" folder):
    python3 06_linked_list/095_find_the_duplicate_number.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: compare every pair of numbers.
# Time: O(n^2)   Space: O(1)
def find_duplicate_brute(nums):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                return nums[i]
    return -1


# ---------------- Approach 2: Optimal (Floyd's cycle detection on the array) ----------------
# Idea: treat nums[i] as a "next pointer": i -> nums[i]. Because a value repeats, two
#       indexes point to the same place, which creates a CYCLE. The duplicate is the
#       entrance of that cycle - find it with Floyd's algorithm.
# Time: O(n)   Space: O(1)
def find_duplicate_optimal(nums):
    slow = fast = nums[0]
    while True:                             # phase 1: meet inside the cycle
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]                          # phase 2: find the cycle entrance
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([1, 3, 4, 2, 2], [3, 1, 3, 4, 2]):     # expected 2, 3
        print("Brute  :", find_duplicate_brute(nums))
        print("Optimal:", find_duplicate_optimal(nums))
