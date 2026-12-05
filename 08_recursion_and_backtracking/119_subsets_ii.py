"""
#119  Subsets II   [Medium | Should]
Category : Recursion & Backtracking  ->  Subsets / Combinations
Link     : https://leetcode.com/problems/subsets-ii/
Problem  : Return all unique subsets of an array that may contain duplicates.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/119_subsets_ii.py
"""

# ---------------- Approach 1: Brute Force (Bitmask + set to remove duplicates) ----------------
# Idea: sort the array, generate ALL 2^n subsets with a bitmask, and store each subset
#       as a tuple in a set - the set throws away repeated subsets.
# Time: O(n * 2^n)   Space: O(n * 2^n)
def subsets_with_dup_brute(nums):
    nums = sorted(nums)
    n = len(nums)
    unique = set()
    for mask in range(1 << n):
        subset = tuple(nums[i] for i in range(n) if (mask >> i) & 1)
        unique.add(subset)
    return [list(s) for s in unique]


# ---------------- Approach 2: Optimal (Backtracking, skip duplicate choices) ----------------
# Idea: sort first so equal numbers sit together. At the SAME recursion level, never
#       pick the same value twice (that would repeat a subset we already built).
# Time: O(n * 2^n)   Space: O(n)
def subsets_with_dup_optimal(nums):
    nums = sorted(nums)
    result = []
    path = []

    def backtrack(start):
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:    # duplicate at this level -> skip
                continue
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 2, 2]                        # expected 6 subsets: [], [1], [1,2], [1,2,2], [2], [2,2]
    print("Brute  :", sorted(subsets_with_dup_brute(nums)))
    print("Optimal:", sorted(subsets_with_dup_optimal(nums)))
