"""
#210  Interleaving String   [Medium | Should]
Category : Dynamic Programming  ->  Subsequence / String DP
Link     : https://leetcode.com/problems/interleaving-string/
Problem  : Is s3 formed by interleaving s1 and s2 (keeping the order of each)?

How to run (open a terminal inside the "python" folder):
    python3 14_dynamic_programming/210_interleaving_string.py
"""

# ---------------- Approach 1: Brute Force (plain recursion) ----------------
# Idea: the next character of s3 must come from the front of s1 OR the front of s2.
#       Try both options.
# Time: O(2^(m+n))   Space: O(m+n)
def is_interleave_brute(s1, s2, s3):
    if len(s1) + len(s2) != len(s3):
        return False

    def match(i, j):
        if i == len(s1) and j == len(s2):
            return True
        k = i + j                           # position in s3 we must produce now
        if i < len(s1) and s1[i] == s3[k] and match(i + 1, j):
            return True
        if j < len(s2) and s2[j] == s3[k] and match(i, j + 1):
            return True
        return False

    return match(0, 0)


# ---------------- Approach 2: Optimal (bottom-up DP) ----------------
# Idea: dp[i][j] = "can the first i chars of s1 and first j chars of s2 interleave into the
#       first i+j chars of s3?". It is true if we can arrive from dp[i-1][j] (taking s1[i-1])
#       or from dp[i][j-1] (taking s2[j-1]).
# Time: O(m*n)   Space: O(n)
def is_interleave_optimal(s1, s2, s3):
    m, n = len(s1), len(s2)
    if m + n != len(s3):
        return False
    dp = [False] * (n + 1)
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 and j == 0:
                dp[j] = True
            elif i == 0:
                dp[j] = dp[j - 1] and s2[j - 1] == s3[j - 1]
            elif j == 0:
                dp[j] = dp[j] and s1[i - 1] == s3[i - 1]
            else:
                from_s1 = dp[j] and s1[i - 1] == s3[i + j - 1]          # dp[j] is still "row i-1"
                from_s2 = dp[j - 1] and s2[j - 1] == s3[i + j - 1]
                dp[j] = from_s1 or from_s2
    return dp[n]


# ---------------- Test ----------------
if __name__ == "__main__":
    tests = [("aabcc", "dbbca", "aadbbcbcac"), ("aabcc", "dbbca", "aadbbbaccc"), ("", "", "")]   # expected True, False, True
    for s1, s2, s3 in tests:
        print("Brute  :", is_interleave_brute(s1, s2, s3))
        print("Optimal:", is_interleave_optimal(s1, s2, s3))
