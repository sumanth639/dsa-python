"""
#124  Permutations II   [Medium | Should]
Category : Recursion & Backtracking  ->  Permutations / Generation
Link     : https://leetcode.com/problems/permutations-ii/
Problem  : Return all UNIQUE permutations of an array that may contain duplicates.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/124_permutations_ii.py
"""

# ---------------- Approach 1: Brute Force (all permutations + set) ----------------
# Idea: generate every arrangement by index (so equal numbers count as different),
#       then use a set of tuples to keep only the unique ones.
# Time: O(n * n!)   Space: O(n * n!)
def permute_unique_brute(nums):
    found = set()
    n = len(nums)

    def build(path, used):
        if len(path) == n:
            found.add(tuple(path))
            return
        for i in range(n):
            if not used[i]:
                used[i] = True
                path.append(nums[i])
                build(path, used)
                path.pop()
                used[i] = False

    build([], [False] * n)
    return [list(t) for t in found]


# ---------------- Approach 2: Optimal (Sort + skip duplicate branches) ----------------
# Idea: sort so equal numbers are neighbours. If nums[i] equals nums[i-1] and the
#       earlier twin is NOT currently used, taking nums[i] would repeat a branch -> skip.
# Time: O(n * n!) worst case (no wasted duplicate work)   Space: O(n)
def permute_unique_optimal(nums):
    nums = sorted(nums)
    n = len(nums)
    result = []
    used = [False] * n
    path = []

    def backtrack():
        if len(path) == n:
            result.append(path[:])
            return
        for i in range(n):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:    # duplicate branch
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 1, 2]                        # expected [[1,1,2],[1,2,1],[2,1,1]]
    print("Brute  :", sorted(permute_unique_brute(nums)))
    print("Optimal:", sorted(permute_unique_optimal(nums)))
