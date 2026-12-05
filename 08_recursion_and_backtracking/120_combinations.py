"""
#120  Combinations   [Medium | Should]
Category : Recursion & Backtracking  ->  Subsets / Combinations
Link     : https://leetcode.com/problems/combinations/
Problem  : Return all combinations of k numbers chosen from 1..n.

How to run (open a terminal inside the "python" folder):
    python3 08_recursion_and_backtracking/120_combinations.py
"""

# ---------------- Approach 1: Brute Force (all subsets, keep size k) ----------------
# Idea: generate every subset of 1..n with a bitmask and keep only those with exactly k numbers.
# Time: O(n * 2^n)   Space: O(C(n,k) * k)
def combine_brute(n, k):
    result = []
    for mask in range(1 << n):
        subset = [i + 1 for i in range(n) if (mask >> i) & 1]
        if len(subset) == k:
            result.append(subset)
    return result


# ---------------- Approach 2: Optimal (Backtracking with pruning) ----------------
# Idea: build the combination number by number. Stop as soon as it has k numbers.
#       Prune: if there are not enough numbers left to reach size k, do not continue.
# Time: O(k * C(n,k))   Space: O(k)
def combine_optimal(n, k):
    result = []
    path = []

    def backtrack(start):
        if len(path) == k:                  # complete combination
            result.append(path[:])
            return
        still_needed = k - len(path)
        for num in range(start, n - still_needed + 2):      # prune: leave room for the rest
            path.append(num)
            backtrack(num + 1)
            path.pop()

    backtrack(1)
    return result


# ---------------- Test ----------------
if __name__ == "__main__":
    n, k = 4, 2                             # expected [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
    print("Brute  :", sorted(combine_brute(n, k)))
    print("Optimal:", sorted(combine_optimal(n, k)))
