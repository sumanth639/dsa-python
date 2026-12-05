"""
#122  Combination Sum II   [Medium | Should]
Category : Recursion & Backtracking  ->  Subsets / Combinations
Link     : https://leetcode.com/problems/combination-sum-ii/
Problem  : Find all unique combinations that add up to target; each candidate may be used ONCE (candidates can repeat).

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/122_combination_sum_ii.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: try every subset of the list (bitmask), keep those whose sum equals target,
#       and use a set of sorted tuples to remove duplicate combinations.
# Time: O(n * 2^n)   Space: O(2^n)
def combination_sum2_brute(candidates, target):
    n = len(candidates)
    found = set()
    for mask in range(1 << n):
        chosen = [candidates[i] for i in range(n) if (mask >> i) & 1]
        if sum(chosen) == target:
            found.add(tuple(sorted(chosen)))
    return [list(t) for t in found]


# ---------------- Approach 2: Optimal (Sort + Backtracking + pruning) ----------------
# Idea: sort. Move forward with i+1 (each number once). Skip equal numbers at the same
#       level (no duplicate combinations). Stop the loop early when a number is too big.
# Time: O(2^n) worst case, much faster with pruning   Space: O(n)
def combination_sum2_optimal(candidates, target):
    candidates = sorted(candidates)
    result = []
    path = []

    def backtrack(start, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:    # skip duplicates at this level
                continue
            if candidates[i] > remaining:   # sorted, so everything after is too big as well
                break
            path.append(candidates[i])
            backtrack(i + 1, remaining - candidates[i])
            path.pop()

    backtrack(0, target)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    candidates, target = [10, 1, 2, 7, 6, 1, 5], 8      # expected [[1,1,6],[1,2,5],[1,7],[2,6]]
    print("Brute  :", sorted(combination_sum2_brute(candidates, target)))
    print("Optimal:", sorted(combination_sum2_optimal(candidates, target)))
