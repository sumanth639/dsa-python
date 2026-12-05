"""
#1  Two Sum   [Easy | Must]
Category : Arrays  ->  Counting / Frequency (HashMap)
Link     : https://leetcode.com/problems/two-sum/
Problem  : Return the indices of the two numbers in nums that add up to target.

How to run (open a terminal inside the "python" folder):
    python3 01_arrays/001_two_sum.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every pair (i, j) and check if they add up to target.
# Time: O(n^2)   Space: O(1)
def two_sum_brute(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):          # j starts after i so we never reuse an element
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


# ---------------- Approach 2: Optimal (HashMap) ----------------
# Idea: for each number, the partner we need is (target - number).
#       Keep a dictionary of numbers we've already seen -> their index.
# Time: O(n)   Space: O(n)
def two_sum_optimal(nums, target):
    seen = {}                               # value -> index
    for i, num in enumerate(nums):
        need = target - num                 # the partner we are looking for
        if need in seen:                    # did we already see it?
            return [seen[need], i]
        seen[num] = i                       # remember this number for later
    return []


# ---------------- Test ----------------
if __name__ == "__main__":
    nums, target = [2, 7, 11, 15], 9        # expected [0, 1]
    print("Brute  :", two_sum_brute(nums, target))
    print("Optimal:", two_sum_optimal(nums, target))
