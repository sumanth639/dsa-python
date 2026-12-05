"""
#121  Combination Sum   [Medium | Must]
Category : Recursion & Backtracking  ->  Subsets / Combinations
Link     : https://leetcode.com/problems/combination-sum/
Problem  : Find all unique combinations of candidates (each usable unlimited times) that add up to target.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/121_combination_sum.py
"""

# ---------------- Approach 1: Brute Force ----------------
# Idea: at every step try EVERY candidate (in any order), stop when the remaining sum is
#       0 (found) or negative (too much). The same combination appears in many orders,
#       so store sorted tuples in a set to remove repeats.
# Time: exponential (many repeated orders)   Space: O(target)
def combination_sum_brute(candidates, target):
    found = set()

    def solve(remaining, path):
        if remaining == 0:
            found.add(tuple(sorted(path)))
            return
        if remaining < 0:
            return
        for c in candidates:
            path.append(c)
            solve(remaining - c, path)
            path.pop()

    solve(target, [])
    return [list(t) for t in found]


# ---------------- Approach 2: Optimal (Backtracking with a start index) ----------------
# Idea: only allow choosing candidates from the CURRENT index onwards. That fixes an
#       order, so each combination is produced exactly once. (Same index again = reuse.)
# Time: O(2^target) roughly   Space: O(target)
def combination_sum_optimal(candidates, target):
    result = []
    path = []

    def backtrack(start, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:   # too big (works as a skip here)
                continue
            path.append(candidates[i])
            backtrack(i, remaining - candidates[i])     # 'i' (not i+1) -> may reuse the same number
            path.pop()

    backtrack(0, target)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    candidates, target = [2, 3, 6, 7], 7    # expected [[2,2,3],[7]]
    print("Brute  :", sorted(combination_sum_brute(candidates, target)))
    print("Optimal:", sorted(combination_sum_optimal(candidates, target)))
