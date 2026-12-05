"""
#199  Perfect Squares   [Medium | Should]
Category : Dynamic Programming  ->  Knapsack / Subset Sum
Link     : https://leetcode.com/problems/perfect-squares/
Problem  : Fewest perfect squares (1, 4, 9, 16, ...) that add up to n.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/199_perfect_squares.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: try every square <= n as the last term: 1 + fewest squares for (n - square).
# Time: exponential   Space: O(n)
def num_squares_brute(n):
    if n == 0:
        return 0
    best = n                                # worst case: n copies of 1
    i = 1
    while i * i <= n:
        best = min(best, 1 + num_squares_brute(n - i * i))
        i += 1
    return best


# ---------------- Approach 2: Optimal (bottom-up DP) ----------------
# Idea: dp[x] = fewest squares summing to x = 1 + min(dp[x - square]) over all squares <= x.
# Time: O(n * sqrt(n))   Space: O(n)
def num_squares_optimal(n):
    dp = [0] + [float("inf")] * n
    for x in range(1, n + 1):
        i = 1
        while i * i <= x:
            dp[x] = min(dp[x], dp[x - i * i] + 1)
            i += 1
    return dp[n]


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (12, 13, 1):                   # expected 3 (4+4+4), 2 (4+9), 1
        print("Brute  :", num_squares_brute(n))
        print("Optimal:", num_squares_optimal(n))
