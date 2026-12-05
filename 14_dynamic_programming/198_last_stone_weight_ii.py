"""
#198  Last Stone Weight II   [Medium | Should]
Category : Dynamic Programming  ->  Knapsack / Subset Sum
Link     : https://leetcode.com/problems/last-stone-weight-ii/
Problem  : Smash stones in pairs (x <= y: both lose x, y becomes y - x). Return the smallest possible weight left at the end.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/198_last_stone_weight_ii.py
"""

# ---------------- Approach 1: Brute Force (try every + / - sign assignment) ----------------
# Idea: the final stone equals |s1 +- s2 +- s3 ...| for some choice of signs. Try all 2^n
#       sign choices and keep the smallest non-negative total.
# Time: O(2^n)   Space: O(n)
def last_stone_weight_ii_brute(stones):
    best = float("inf")

    def go(i, current):
        nonlocal best
        if i == len(stones):
            if current >= 0:
                best = min(best, current)
            return
        go(i + 1, current + stones[i])
        go(i + 1, current - stones[i])

    go(0, 0)
    return best


# ---------------- Approach 2: Optimal (split into two groups as equal as possible: knapsack) ----------------
# Idea: split stones into two groups with sums A and B; the answer is |A - B| = total - 2*A.
#       Make A (the smaller group) as big as possible but <= total/2 using a subset-sum DP.
# Time: O(n * total)   Space: O(total)
def last_stone_weight_ii_optimal(stones):
    total = sum(stones)
    half = total // 2
    dp = [False] * (half + 1)
    dp[0] = True
    for stone in stones:
        for s in range(half, stone - 1, -1):
            if dp[s - stone]:
                dp[s] = True
    for s in range(half, -1, -1):           # largest reachable sum not above half
        if dp[s]:
            return total - 2 * s
    return total


# ---------------- Test ----------------
if __name__ == "__main__":
    for stones in ([2, 7, 4, 1, 8, 1], [31, 26, 33, 21, 40]):       # expected 1, 5
        print("Brute  :", last_stone_weight_ii_brute(stones))
        print("Optimal:", last_stone_weight_ii_optimal(stones))
