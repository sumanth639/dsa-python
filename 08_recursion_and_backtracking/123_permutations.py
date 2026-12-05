"""
#123  Permutations   [Medium | Must]
Category : Recursion & Backtracking  ->  Permutations / Generation
Link     : https://leetcode.com/problems/permutations/
Problem  : Return all permutations of an array of distinct numbers.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/123_permutations.py
"""

# ---------------- Approach 1: Brute Force (build a path, check "already used?" by scanning) ----------------
# Idea: fill positions one by one. For each position try every number that is not
#       already in the path (checked with 'in', which scans the list).
# Time: O(n * n!)   Space: O(n)
def permute_brute(nums):
    result = []

    def build(path):
        if len(path) == len(nums):
            result.append(path[:])
            return
        for x in nums:
            if x not in path:               # O(n) scan to see if x was used
                path.append(x)
                build(path)
                path.pop()

    build([])
    return result


# ---------------- Approach 2: Optimal (Backtracking by swapping, in-place) ----------------
# Idea: position 'first' must receive each of the remaining numbers in turn: swap it in,
#       recurse for the next position, then swap back. No 'used' bookkeeping needed.
# Time: O(n * n!)   Space: O(n)
def permute_optimal(nums):
    nums = nums[:]
    result = []

    def backtrack(first):
        if first == len(nums):
            result.append(nums[:])
            return
        for i in range(first, len(nums)):
            nums[first], nums[i] = nums[i], nums[first]     # choose
            backtrack(first + 1)                            # explore
            nums[first], nums[i] = nums[i], nums[first]     # un-choose (swap back)

    backtrack(0)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    nums = [1, 2, 3]                        # expected 6 permutations
    print("Brute  :", sorted(permute_brute(nums)))
    print("Optimal:", sorted(permute_optimal(nums)))
