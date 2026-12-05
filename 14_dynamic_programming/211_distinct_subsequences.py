"""
#211  Distinct Subsequences   [Hard | Stretch]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/distinct-subsequences/
Problem  : Count the distinct subsequences of s that equal t.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/211_distinct_subsequences.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: look at the first characters. If they match we may USE s[i] for t[j] or SKIP s[i];
#       if they differ we must skip s[i].
# Time: O(2^m)   Space: O(m)
def num_distinct_brute(s, t):
    def count(i, j):
        if j == len(t):
            return 1                        # matched all of t
        if i == len(s):
            return 0                        # ran out of s
        total = count(i + 1, j)             # skip s[i]
        if s[i] == t[j]:
            total += count(i + 1, j + 1)    # use s[i] to match t[j]
        return total

    return count(0, 0)


# ---------------- Approach 2: Optimal (1D DP) ----------------
# Idea: dp[j] = number of ways to form the first j chars of t from the part of s seen so far.
#       For each char of s, update j from high to low: if s[i] == t[j-1] then dp[j] += dp[j-1].
# Time: O(m*n)   Space: O(n)
def num_distinct_optimal(s, t):
    dp = [0] * (len(t) + 1)
    dp[0] = 1                               # the empty string can be formed in exactly one way
    for ch in s:
        for j in range(len(t), 0, -1):      # go backwards so each char of s is used once
            if ch == t[j - 1]:
                dp[j] += dp[j - 1]
    return dp[len(t)]


# ---------------- Test ----------------
if __name__ == "__main__":
    for s, t in (("rabbbit", "rabbit"), ("babgbag", "bag")):        # expected 3, 5
        print("Brute  :", num_distinct_brute(s, t))
        print("Optimal:", num_distinct_optimal(s, t))
