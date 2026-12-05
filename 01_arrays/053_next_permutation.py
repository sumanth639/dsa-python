"""
#53  Next Permutation   [Medium | Should]
Category : Arrays  ->  Matrix / In-place
Link     : https://leetcode.com/problems/next-permutation/
Problem  : Rearrange nums into the next lexicographically greater permutation (or the smallest if none).

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/053_next_permutation.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: generate EVERY permutation, sort them, find the current one, take the next.
# Time: O(n! * n)   Space: O(n! * n)
from itertools import permutations


def next_permutation_brute(nums):
    all_perms = sorted(set(permutations(nums)))
    index = all_perms.index(tuple(nums))
    nxt = all_perms[(index + 1) % len(all_perms)]    # wrap around to the smallest
    return list(nxt)


# ---------------- Approach 2: Optimal (find pivot, swap, reverse) ----------------
# Idea: 1) from the right find the first index i where nums[i] < nums[i+1] (the "pivot").
#       2) from the right find the first number bigger than nums[i] and swap them.
#       3) reverse everything after i to make that part as small as possible.
# Time: O(n)   Space: O(1)
def next_permutation_optimal(nums):
    n = len(nums)
    i = n - 2
    while i >= 0 and nums[i] >= nums[i + 1]:    # step 1: find the pivot
        i -= 1
    if i >= 0:
        j = n - 1
        while nums[j] <= nums[i]:               # step 2: next bigger number from the right
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    left, right = i + 1, n - 1                  # step 3: reverse the tail
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    return nums


# ---------------- Test ----------------
if __name__ == "__main__":
    for nums in ([1, 2, 3], [3, 2, 1], [1, 1, 5]):  # expected [1,3,2], [1,2,3], [1,5,1]
        print("Brute  :", next_permutation_brute(nums[:]))
        print("Optimal:", next_permutation_optimal(nums[:]))
