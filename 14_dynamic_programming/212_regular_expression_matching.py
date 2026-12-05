"""
#212  Regular Expression Matching   [Hard | Stretch]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/regular-expression-matching/
Problem  : Implement regular expression matching with '.' (any one char) and '*' (zero or more of the previous char) for the WHOLE string.

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/212_regular_expression_matching.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: look at the pattern. If the next pattern char is followed by '*', either skip that
#       "x*" entirely (zero copies) or consume one matching char of s and stay on the same "x*".
# Time: exponential   Space: O(m+n)
def is_match_brute(s, p):
    def match(i, j):
        if j == len(p):
            return i == len(s)              # pattern finished: string must be finished too
        first_matches = i < len(s) and p[j] in (s[i], ".")
        if j + 1 < len(p) and p[j + 1] == "*":
            return match(i, j + 2) or (first_matches and match(i + 1, j))
        return first_matches and match(i + 1, j + 1)

    return match(0, 0)


# ---------------- Approach 2: Optimal (bottom-up DP) ----------------
# Idea: dp[i][j] = "do the first i chars of s match the first j chars of p?".
#       Fill it with the same rules as the recursion; the answer is dp[m][n].
# Time: O(m*n)   Space: O(m*n)
def is_match_optimal(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True                         # empty matches empty
    for j in range(2, n + 1):               # patterns like "a*b*" can match the empty string
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 2]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                dp[i][j] = dp[i][j - 2]     # zero copies of the previous char
                if p[j - 2] in (s[i - 1], "."):
                    dp[i][j] = dp[i][j] or dp[i - 1][j]     # one more copy
            elif p[j - 1] in (s[i - 1], "."):
                dp[i][j] = dp[i - 1][j - 1]
    return dp[m][n]


# ---------------- Test ----------------
if __name__ == "__main__":
    for s, p in (("aa", "a"), ("aa", "a*"), ("ab", ".*"), ("mississippi", "mis*is*p*.")):   # expected False, True, True, False
        print("Brute  :", is_match_brute(s, p))
        print("Optimal:", is_match_optimal(s, p))
