"""
#118  Subsets   [Medium | Must]
Category : Recursion & Backtracking  ->  Subsets / Combinations
Link     : https://leetcode.com/problems/subsets/
Problem  : Return all possible subsets (the power set) of an array of distinct numbers.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/118_subsets.py
"""

# ---------------- Approach 1: Brute Force (Bitmask) ----------------
# Idea: n numbers -> 2^n subsets. Each number from 0 to 2^n - 1, written in binary,
#       tells us which elements to take (bit i = 1 means "take nums[i]").
# Time: O(n * 2^n)   Space: O(n * 2^n)
def subsets_brute(nums):
    n = len(nums)
    result = []
    for mask in range(1 << n):              # 1 << n  is  2^n
        subset = []
        for i in range(n):
            if (mask >> i) & 1:             # is bit i switched on?
                subset.append(nums[i])
        result.append(subset)
    return result


# ---------------- Approach 2: Optimal (Backtracking: choose / explore / un-choose) ----------------
# Idea: build subsets step by step. Every partial 'path' is itself a valid subset, so
#       save it. Then try adding each later number, recurse, and REMOVE it again (backtrack).
# Time: O(n * 2^n)   Space: O(n) recursion
def subsets_optimal(nums):
    result = []
    path = []

    def backtrack(start):
        result.append(path[:])              # save a COPY of the current subset
        for i in range(start, len(nums)):
            path.append(nums[i])            # choose
            backtrack(i + 1)                # explore (only use later numbers)
            path.pop()                      # un-choose

    backtrack(0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 2, 3]                        # expected 8 subsets: [], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]
    print("Brute  :", sorted(subsets_brute(nums)))
    print("Optimal:", sorted(subsets_optimal(nums)))
